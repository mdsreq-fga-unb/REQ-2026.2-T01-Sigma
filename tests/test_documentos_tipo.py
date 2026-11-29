"""Tipo do documento aceito pelo código ou pelo nome da tela (UC05 / issue #136)."""
import pytest

from app.core.config import settings
from app.models.documento import TipoDocumento
from app.services.service_documento import (
    ORDEM_TIPOS_DOCUMENTO,
    ROTULOS_TIPO_DOCUMENTO,
    _normalizar_tipo,
    _parse_tipo_documento,
)
from app.core.exceptions import DadosInvalidosError
from tests.fixtures_termos import cabecalhos, criar_aluno, criar_matricula

PDF = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n%%EOF\n"


@pytest.fixture(autouse=True)
def diretorio_upload_temporario(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "upload_dir", str(tmp_path))


@pytest.mark.parametrize(
    "digitado",
    [
        "CERTIDAO_NASCIMENTO",
        "certidao_nascimento",
        "Certidão de nascimento",
        "CERTIDÃO DE NASCIMENTO",
        "certidao de nascimento",
        "  Certidão   de nascimento  ",
    ],
)
def test_codigo_e_nome_da_tela_levam_ao_mesmo_tipo(digitado):
    assert _parse_tipo_documento(digitado) is TipoDocumento.CERTIDAO_NASCIMENTO


@pytest.mark.parametrize(
    "digitado,esperado",
    [
        ("Cartão de vacina", TipoDocumento.CARTAO_VACINA),
        ("2 fotos 3×4", TipoDocumento.FOTO_3X4),
        ("Foto 3x4", TipoDocumento.FOTO_3X4),
        ("Requerimento de matrícula (assinado)", TipoDocumento.REQUERIMENTO_ASSINADO),
        ("Requerimento de matrícula", TipoDocumento.REQUERIMENTO_ASSINADO),
        ("Ficha socioeconômica", TipoDocumento.SOCIOECONOMICA_ASSINADA),
        ("Saída do aluno", TipoDocumento.SAIDA_ASSINADO),
        ("compromisso escolar (assinado)", TipoDocumento.COMPROMISSO_ASSINADO),
    ],
)
def test_variacoes_do_nome_da_tela(digitado, esperado):
    assert _parse_tipo_documento(digitado) is esperado


def test_nenhum_nome_aceito_aponta_para_dois_tipos():
    vistos: dict[str, TipoDocumento] = {}
    for tipo in TipoDocumento:
        rotulo = ROTULOS_TIPO_DOCUMENTO[tipo]
        for nome in (tipo.name, rotulo, rotulo.split(" (")[0], tipo.value):
            chave = _normalizar_tipo(nome)
            assert vistos.setdefault(chave, tipo) is tipo, f"{nome!r} serviria para dois tipos"


@pytest.mark.parametrize("digitado", ["", "   ", "Carteira de trabalho", "certidao", "CERTIDAO_NASCIMENTO_X"])
def test_tipo_desconhecido_e_recusado_com_as_opcoes(digitado):
    with pytest.raises(DadosInvalidosError) as erro:
        _parse_tipo_documento(digitado)

    mensagem = erro.value.erros[0]["msg"]
    assert erro.value.erros[0]["loc"] == ["body", "tipo"]
    assert all(ROTULOS_TIPO_DOCUMENTO[tipo] in mensagem for tipo in ORDEM_TIPOS_DOCUMENTO)


def test_anexar_os_dez_tipos_pelo_nome_da_tela(client, db_session, test_user):
    aluno = criar_aluno(db_session)
    criar_matricula(db_session, aluno)
    headers = cabecalhos(test_user)

    for tipo in ORDEM_TIPOS_DOCUMENTO:
        resposta = client.post(
            f"/alunos/{aluno.id}/documentos",
            headers=headers,
            data={"tipo": ROTULOS_TIPO_DOCUMENTO[tipo]},
            files={"arquivo": ("doc.pdf", PDF, "application/pdf")},
        )
        assert resposta.status_code == 201, resposta.text

    # A resposta continua com o código, que é o que o frontend usa.
    assert [item["tipo"] for item in resposta.json()["itens"]] == [tipo.name for tipo in ORDEM_TIPOS_DOCUMENTO]


def test_api_recusa_tipo_desconhecido_com_422(client, db_session, test_user):
    aluno = criar_aluno(db_session)
    criar_matricula(db_session, aluno)

    resposta = client.post(
        f"/alunos/{aluno.id}/documentos",
        headers=cabecalhos(test_user),
        data={"tipo": "Carteira de trabalho"},
        files={"arquivo": ("doc.pdf", PDF, "application/pdf")},
    )

    assert resposta.status_code == 422
    assert resposta.json()["detail"][0]["msg"].startswith("Tipo de documento inválido. Use um destes: Certidão de nascimento;")
