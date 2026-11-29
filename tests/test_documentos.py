"""Testes da API de documentos digitais do card do aluno (UC05 / issue #138)."""
from datetime import date
from pathlib import Path
from unittest.mock import patch

import pytest
from sqlalchemy.exc import OperationalError

from app.core.config import settings
from app.models.aluno import StatusAluno
from app.models.documento import Documento, TipoDocumento
from app.models.termo_comp import ModalidadeEnsino, RegimeAtendimento, TermoCompromisso
from tests.fixtures_termos import cabecalhos, criar_aluno, criar_matricula

PDF_VALIDO = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n%%EOF\n"
PDF_SUBSTITUTO = b"%PDF-1.7\n%substituto\n%%EOF\n"


@pytest.fixture(autouse=True)
def diretorio_upload_temporario(tmp_path, monkeypatch):
    """Isola os arquivos gravados em disco em um diretório temporário por teste."""
    monkeypatch.setattr(settings, "upload_dir", str(tmp_path))
    return tmp_path


@pytest.fixture
def aluno_e_matricula(db_session):
    aluno = criar_aluno(db_session)
    matricula = criar_matricula(db_session, aluno)
    return aluno, matricula


@pytest.fixture
def auth(test_user):
    return cabecalhos(test_user)


def _arquivo(nome: str = "certidao.pdf", conteudo: bytes = PDF_VALIDO, mime: str = "application/pdf"):
    return {"arquivo": (nome, conteudo, mime)}


# Autenticação e autorização (401 / 403)


def test_rotas_exigem_token_e_conta_ativa(client, inactive_user, aluno_e_matricula):
    aluno, _ = aluno_e_matricula
    inativo_headers = cabecalhos(inactive_user)

    for method, url, kwargs in (
        ("get", f"/alunos/{aluno.id}/documentos", {}),
        ("post", f"/alunos/{aluno.id}/documentos", {"data": {"tipo": "CERTIDAO_NASCIMENTO"}, "files": _arquivo()}),
        ("put", f"/alunos/{aluno.id}/documentos/1", {"files": _arquivo()}),
        ("get", f"/alunos/{aluno.id}/documentos/1/arquivo", {}),
    ):
        sem_token = getattr(client, method)(url, **kwargs)
        assert sem_token.status_code == 401

        conta_inativa = getattr(client, method)(url, headers=inativo_headers, **kwargs)
        assert conta_inativa.status_code == 403


# FP01 / RF14 / RF16: Anexar, listar e baixar


def test_anexar_listar_e_baixar_pdf_valido(client, db_session, aluno_e_matricula, auth, tmp_path):
    aluno, matricula = aluno_e_matricula
    db_session.add(
        TermoCompromisso(
            id_matricula=matricula.id,
            nome_responsavel="Maria",
            cpf_responsavel="52998224725",
            modalidade=ModalidadeEnsino.CRECHE,
            regime=RegimeAtendimento.TEMPO_INTEGRAL,
            assinatura=True,
            data_assinatura=date(2026, 11, 20),
        )
    )
    db_session.commit()

    res_post = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "CERTIDAO_NASCIMENTO"},
        files=_arquivo("../../segredo/minha certidao.pdf", PDF_VALIDO),
    )
    assert res_post.status_code == 201
    corpo = res_post.json()
    assert corpo["dataAceiteCompromisso"] == "2026-11-20"
    assert len(corpo["itens"]) == 1
    item = corpo["itens"][0]
    assert item["tipo"] == "CERTIDAO_NASCIMENTO"
    assert item["nomeArquivo"] == "minha certidao.pdf"

    # Nome no disco é UUID (nunca o nome enviado pelo cliente) e caminho nunca vaza na API
    arquivos_disco = list(tmp_path.iterdir())
    assert len(arquivos_disco) == 1
    assert arquivos_disco[0].name != "minha certidao.pdf"
    assert str(tmp_path) not in res_post.text

    res_get = client.get(f"/alunos/{aluno.id}/documentos", headers=auth)
    assert res_get.status_code == 200
    assert res_get.json()["itens"][0]["id"] == item["id"]

    res_download = client.get(f"/alunos/{aluno.id}/documentos/{item['id']}/arquivo", headers=auth)
    assert res_download.status_code == 200
    assert res_download.headers["content-type"] == "application/pdf"
    assert res_download.headers["cache-control"] == "no-store"
    assert "minha%20certidao.pdf" in res_download.headers["content-disposition"]
    assert res_download.content == PDF_VALIDO


def test_anexar_tipo_duplicado_retorna_409(client, aluno_e_matricula, auth):
    aluno, _ = aluno_e_matricula
    res1 = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "FOTO_3X4"},
        files=_arquivo("foto.pdf"),
    )
    assert res1.status_code == 201

    res2 = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "FOTO_3X4"},
        files=_arquivo("foto2.pdf"),
    )
    assert res2.status_code == 409


# RN05 / FE01 e limite de tamanho (422 / 413)


def test_arquivo_nao_pdf_ou_renomeado_retorna_422_e_nao_grava(client, db_session, aluno_e_matricula, auth, tmp_path):
    aluno, _ = aluno_e_matricula
    res = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "CARTAO_VACINA"},
        files=_arquivo("falso.pdf", b"\x89PNG\r\n\x1a\nfalso"),
    )
    assert res.status_code == 422
    assert res.json()["detail"] == "formato de arquivo inválido"
    assert list(tmp_path.iterdir()) == []
    assert db_session.query(Documento).count() == 0


def test_arquivo_acima_do_limite_retorna_413(client, aluno_e_matricula, auth, monkeypatch, tmp_path):
    aluno, _ = aluno_e_matricula
    monkeypatch.setattr(settings, "max_upload_size_mb", 1)
    conteudo_grande = b"%PDF-1.4\n" + (b"a" * (1024 * 1024 + 10))

    res = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "HISTORICO_ESCOLAR"},
        files=_arquivo("grande.pdf", conteudo_grande),
    )
    assert res.status_code == 413
    assert list(tmp_path.iterdir()) == []


# FA01 / RF15: Substituição sem arquivo órfão


def test_substituir_documento_remove_arquivo_antigo_e_disponibiliza_novo(
    client, aluno_e_matricula, auth, tmp_path
):
    aluno, _ = aluno_e_matricula
    res_post = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "COMPROVANTE_RESIDENCIA"},
        files=_arquivo("conta_antiga.pdf", PDF_VALIDO),
    )
    doc_id = res_post.json()["itens"][0]["id"]
    arquivo_antigo = list(tmp_path.iterdir())[0]

    res_put = client.put(
        f"/alunos/{aluno.id}/documentos/{doc_id}",
        headers=auth,
        files=_arquivo("conta_nova.pdf", PDF_SUBSTITUTO),
    )
    assert res_put.status_code == 200
    assert res_put.json()["itens"][0]["nomeArquivo"] == "conta_nova.pdf"

    arquivos_atuais = list(tmp_path.iterdir())
    assert len(arquivos_atuais) == 1
    assert not arquivo_antigo.exists()

    res_download = client.get(f"/alunos/{aluno.id}/documentos/{doc_id}/arquivo", headers=auth)
    assert res_download.status_code == 200
    assert res_download.content == PDF_SUBSTITUTO


# RN10: Matrícula inativa


def test_matricula_inativa_bloqueia_anexo_e_substituicao_mas_permite_listar_e_baixar(
    client, db_session, aluno_e_matricula, auth
):
    aluno, _ = aluno_e_matricula
    res_post = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "REQUERIMENTO_ASSINADO"},
        files=_arquivo("req.pdf", PDF_VALIDO),
    )
    doc_id = res_post.json()["itens"][0]["id"]

    aluno.status = StatusAluno.INATIVO
    db_session.commit()

    assert client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "CERTIDAO_NASCIMENTO"},
        files=_arquivo("certidao.pdf"),
    ).status_code == 409

    assert client.put(
        f"/alunos/{aluno.id}/documentos/{doc_id}",
        headers=auth,
        files=_arquivo("req_novo.pdf", PDF_SUBSTITUTO),
    ).status_code == 409

    assert client.get(f"/alunos/{aluno.id}/documentos", headers=auth).status_code == 200
    res_dl = client.get(f"/alunos/{aluno.id}/documentos/{doc_id}/arquivo", headers=auth)
    assert res_dl.status_code == 200
    assert res_dl.content == PDF_VALIDO


# FE03: Falha no banco não deixa arquivo órfão


def test_falha_banco_no_anexo_retorna_503_e_remove_arquivo_do_disco(
    client, db_session, aluno_e_matricula, auth, tmp_path
):
    aluno, _ = aluno_e_matricula
    with patch.object(db_session, "commit", side_effect=OperationalError("stmt", {}, Exception("db down"))):
        res = client.post(
            f"/alunos/{aluno.id}/documentos",
            headers=auth,
            data={"tipo": "CERTIDAO_NASCIMENTO"},
            files=_arquivo("certidao.pdf"),
        )
    assert res.status_code == 503
    assert list(tmp_path.iterdir()) == []


def test_falha_banco_na_substituicao_retorna_503_e_preserva_arquivo_antigo(
    client, db_session, aluno_e_matricula, auth, tmp_path
):
    aluno, _ = aluno_e_matricula
    res_post = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "CERTIDAO_NASCIMENTO"},
        files=_arquivo("certidao.pdf", PDF_VALIDO),
    )
    doc_id = res_post.json()["itens"][0]["id"]

    with patch.object(db_session, "commit", side_effect=OperationalError("stmt", {}, Exception("db down"))):
        res_put = client.put(
            f"/alunos/{aluno.id}/documentos/{doc_id}",
            headers=auth,
            files=_arquivo("nova.pdf", PDF_SUBSTITUTO),
        )
    assert res_put.status_code == 503
    arquivos = list(tmp_path.iterdir())
    assert len(arquivos) == 1
    assert Path(arquivos[0]).read_bytes() == PDF_VALIDO


# FE02: Arquivo ausente no armazenamento


def test_arquivo_ausente_no_disco_retorna_503_sem_vazar_caminho(
    client, aluno_e_matricula, auth, tmp_path
):
    aluno, _ = aluno_e_matricula
    res_post = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "USO_IMAGEM_ASSINADO"},
        files=_arquivo("imagem.pdf", PDF_VALIDO),
    )
    doc_id = res_post.json()["itens"][0]["id"]
    for arquivo in tmp_path.iterdir():
        arquivo.unlink()

    res_dl = client.get(f"/alunos/{aluno.id}/documentos/{doc_id}/arquivo", headers=auth)
    assert res_dl.status_code == 503
    assert res_dl.json()["detail"] == "arquivo indisponível no momento, tente novamente"
    assert str(tmp_path) not in res_dl.text


# RF17: Histórico registra anexo e substituição, mas não download


def test_historico_registra_anexo_e_substituicao_mas_nao_download(
    client, aluno_e_matricula, auth
):
    aluno, _ = aluno_e_matricula
    res_post = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=auth,
        data={"tipo": "CERTIDAO_NASCIMENTO"},
        files=_arquivo("certidao_v1.pdf", PDF_VALIDO),
    )
    doc_id = res_post.json()["itens"][0]["id"]

    client.put(
        f"/alunos/{aluno.id}/documentos/{doc_id}",
        headers=auth,
        files=_arquivo("certidao_v2.pdf", PDF_SUBSTITUTO),
    )
    client.get(f"/alunos/{aluno.id}/documentos/{doc_id}/arquivo", headers=auth)

    res_hist = client.get(f"/alunos/{aluno.id}/historico?ficha=documentos", headers=auth)
    assert res_hist.status_code == 200
    itens = res_hist.json()["items"]
    assert len(itens) == 2
    assert (itens[0]["valor_anterior"], itens[0]["valor_novo"]) == ("certidao_v1.pdf", "certidao_v2.pdf")
    assert (itens[1]["valor_anterior"], itens[1]["valor_novo"]) == (None, "certidao_v1.pdf")
