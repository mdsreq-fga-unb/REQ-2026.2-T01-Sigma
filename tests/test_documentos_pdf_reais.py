"""Anexação de documentos com PDFs reais (UC05 / RF14 / RF15 / issue #136).

Os testes de `test_documentos.py` usam PDFs mínimos escritos à mão. Aqui os arquivos são gerados
como na prática: pelo próprio sistema (WeasyPrint), por digitalização (imagem em PDF), com várias
páginas e com tamanho perto do limite. O download precisa devolver exatamente o arquivo enviado.
"""
import io
import random
from urllib.parse import quote

import pytest
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject

from app.core.config import settings
from tests.fixtures_termos import cabecalhos, criar_aluno, criar_matricula, pular_sem_pdf

LIMITE_BYTES = settings.max_upload_size_mb * 1024 * 1024


@pytest.fixture(autouse=True)
def diretorio_upload_temporario(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "upload_dir", str(tmp_path))
    return tmp_path


@pytest.fixture
def aluno(db_session):
    aluno = criar_aluno(db_session)
    criar_matricula(db_session, aluno)
    return aluno


@pytest.fixture
def auth(test_user):
    return cabecalhos(test_user)


# ---------------------------------------------------------------------------
# Geração de PDFs reais
# ---------------------------------------------------------------------------


def _pdf_digitalizado(paginas: int = 1, largura: int = 1240, altura: int = 1754) -> bytes:
    """Como um documento escaneado: cada página é uma imagem JPEG (A4 a 150 dpi)."""
    gerador = random.Random(136)
    imagens = []
    for _ in range(paginas):
        ruido = bytes(gerador.getrandbits(8) for _ in range(largura * altura // 16))
        imagem = Image.frombytes("L", (largura // 4, altura // 4), ruido).resize((largura, altura)).convert("RGB")
        imagens.append(imagem)
    saida = io.BytesIO()
    imagens[0].save(saida, "PDF", resolution=150, save_all=True, append_images=imagens[1:])
    return saida.getvalue()


def _pdf_com_tamanho(alvo: int) -> bytes:
    """PDF válido de uma página com exatamente `alvo` bytes (o excesso vai num objeto de dados)."""

    def montar(tamanho_dados: int) -> bytes:
        escritor = PdfWriter()
        escritor.add_blank_page(width=595, height=842)
        dados = DecodedStreamObject()
        dados.set_data(b"0" * tamanho_dados)
        escritor._root_object[NameObject("/SigmaDados")] = escritor._add_object(dados)
        saida = io.BytesIO()
        escritor.write(saida)
        return saida.getvalue()

    tamanho = alvo - len(montar(0))
    pdf = montar(tamanho)
    pdf = montar(tamanho + alvo - len(pdf))  # ajusta a diferença de dígitos do /Length e do xref
    assert len(pdf) == alvo
    return pdf


def _paginas(conteudo: bytes) -> int:
    return len(PdfReader(io.BytesIO(conteudo)).pages)


def _anexar(client, auth, aluno, conteudo: bytes, nome: str = "documento.pdf", mime: str = "application/pdf",
            tipo: str = "CERTIDAO_NASCIMENTO"):
    """Mesmo formato do frontend: multipart com `tipo` e `arquivo`."""
    return client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": tipo},
        files={"arquivo": (nome, conteudo, mime)},
    )


def _baixar(client, auth, aluno, id_doc: str):
    return client.get(f"/alunos/{aluno.id}/documentos/{id_doc}/arquivo", headers=auth)


def _anexar_e_baixar(client, auth, aluno, conteudo: bytes, **kwargs):
    resposta = _anexar(client, auth, aluno, conteudo, **kwargs)
    assert resposta.status_code == 201, resposta.text
    item = resposta.json()["itens"][0]
    download = _baixar(client, auth, aluno, item["id"])
    assert download.status_code == 200
    assert download.headers["content-type"] == "application/pdf"
    return item, download


# ---------------------------------------------------------------------------
# PDFs aceitos
# ---------------------------------------------------------------------------


@pular_sem_pdf
def test_pdf_gerado_pelo_proprio_sistema_e_aceito_e_volta_igual(client, auth, aluno, diretorio_upload_temporario):
    from weasyprint import HTML

    pdf = HTML(string="<h1>Requerimento de matrícula</h1><p>Assinado pela responsável.</p>").write_pdf()

    _item, download = _anexar_e_baixar(client, auth, aluno, pdf, tipo="REQUERIMENTO_ASSINADO")

    assert download.content == pdf
    assert _paginas(download.content) == 1
    assert [arquivo.read_bytes() for arquivo in diretorio_upload_temporario.iterdir()] == [pdf]


def test_pdf_digitalizado_de_varias_paginas_e_aceito_e_volta_igual(client, auth, aluno):
    pdf = _pdf_digitalizado(paginas=3)

    _item, download = _anexar_e_baixar(client, auth, aluno, pdf, tipo="CARTAO_VACINA")

    assert download.content == pdf
    assert _paginas(download.content) == 3


def test_pdf_real_logo_abaixo_do_limite_e_aceito(client, auth, aluno):
    pdf = _pdf_com_tamanho(LIMITE_BYTES)

    _item, download = _anexar_e_baixar(client, auth, aluno, pdf)

    assert len(download.content) == LIMITE_BYTES
    assert _paginas(download.content) == 1


def test_um_byte_acima_do_limite_retorna_413_e_nao_grava(client, auth, aluno, diretorio_upload_temporario):
    pdf = _pdf_com_tamanho(LIMITE_BYTES + 1)

    resposta = _anexar(client, auth, aluno, pdf)

    assert resposta.status_code == 413
    assert resposta.json()["detail"] == f"O arquivo excede o limite máximo de {settings.max_upload_size_mb} MB."
    assert list(diretorio_upload_temporario.iterdir()) == []


@pytest.mark.parametrize("mime", ["application/pdf", "application/octet-stream", "application/x-pdf", ""])
def test_tipo_informado_pelo_navegador_nao_impede_pdf_valido(client, auth, aluno, mime):
    assert _anexar(client, auth, aluno, _pdf_digitalizado(), mime=mime).status_code == 201


def test_nome_com_acentos_espacos_e_extensao_maiuscula_e_preservado(client, auth, aluno):
    nome = "Certidão de Nascimento - Ana Júlia.PDF"

    item, download = _anexar_e_baixar(client, auth, aluno, _pdf_digitalizado(), nome=nome)

    assert item["nomeArquivo"] == nome
    assert f"filename*=UTF-8''{quote(nome, safe='')}" in download.headers["content-disposition"]


@pytest.mark.parametrize("prefixo", [b"\xef\xbb\xbf", b"\r\n", b"\x00" * 1019])
def test_pdf_com_bytes_antes_do_cabecalho_e_aceito_e_volta_igual(client, auth, aluno, prefixo):
    pdf = prefixo + _pdf_digitalizado()

    _item, download = _anexar_e_baixar(client, auth, aluno, pdf)

    assert download.content == pdf


def test_substituir_por_pdf_digitalizado(client, auth, aluno):
    anexo = _anexar(client, auth, aluno, _pdf_com_tamanho(2048))
    id_doc = anexo.json()["itens"][0]["id"]
    novo = _pdf_digitalizado(paginas=2)

    resposta = client.put(
        f"/alunos/{aluno.id}/documentos/{id_doc}",
        headers=auth,
        files={"arquivo": ("certidao_nova.pdf", novo, "application/pdf")},
    )

    assert resposta.status_code == 200
    assert _baixar(client, auth, aluno, id_doc).content == novo


# ---------------------------------------------------------------------------
# Arquivos recusados
# ---------------------------------------------------------------------------


def _jpeg() -> bytes:
    saida = io.BytesIO()
    Image.new("RGB", (40, 40), "white").save(saida, "JPEG")
    return saida.getvalue()


@pytest.mark.parametrize(
    "nome,conteudo",
    [
        ("foto.pdf", _jpeg()),  # imagem renomeada para .pdf
        ("contrato.pdf", b"PK\x03\x04" + b"\x00" * 100),  # .docx renomeado
        ("texto.pdf", "Comprovante de residência".encode()),
        ("vazio.pdf", b""),
        ("tarde.pdf", b" " * 1024 + b"%PDF-1.7\n%%EOF\n"),  # cabeçalho depois dos primeiros 1024 bytes
    ],
)
def test_arquivo_que_nao_e_pdf_retorna_422_e_nao_grava(client, auth, aluno, diretorio_upload_temporario, nome, conteudo):
    resposta = _anexar(client, auth, aluno, conteudo, nome=nome)

    assert resposta.status_code == 422
    assert resposta.json()["detail"] == "formato de arquivo inválido"
    assert list(diretorio_upload_temporario.iterdir()) == []
