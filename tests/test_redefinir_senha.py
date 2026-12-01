"""Troca da própria senha pelo usuário logado (issue #136): PUT /usuarios/redefinir-senha."""
from unittest.mock import patch

import pytest
from sqlalchemy.exc import OperationalError

from app.core.security import get_password_hash, verify_password
from app.models.ops import Operacao, Tipo
from app.models.user import Usuario
from tests.fixtures_termos import cabecalhos, client_real, criar_usuario, db_real  # noqa: F401

URL = "/usuarios/redefinir-senha"
SENHA_ATUAL = "Senha@123"  # senha do `test_user` (conftest)
NOVA_SENHA = "NovaSenha#2026"


def _redefinir(client, usuario, senha_atual=SENHA_ATUAL, nova_senha=NOVA_SENHA):
    return client.put(URL, json={"senha_atual": senha_atual, "nova_senha": nova_senha}, headers=cabecalhos(usuario))


def _login(client, email, senha):
    return client.post("/auth/login", json={"email": email, "senha": senha})


def _hash_no_banco(db, usuario) -> str:
    db.expire_all()
    return db.get(Usuario, usuario.id).senha_hash


def _operacoes_de_senha(db) -> list[Operacao]:
    return db.query(Operacao).filter(Operacao.tipo == Tipo.ALTERACAO_SENHA).all()


def test_usuario_ativo_troca_a_propria_senha_e_entra_com_a_nova(client, db_session, test_user):
    resposta = _redefinir(client, test_user)

    assert resposta.status_code == 204
    assert resposta.content == b""
    assert resposta.headers.get("X-Renewed-Token")
    assert verify_password(NOVA_SENHA, _hash_no_banco(db_session, test_user))
    assert _login(client, test_user.email, NOVA_SENHA).status_code == 200
    assert _login(client, test_user.email, SENHA_ATUAL).status_code == 401


def test_troca_de_senha_fica_na_auditoria_sem_nenhuma_senha(client, db_session, test_user):
    _redefinir(client, test_user)

    operacoes = _operacoes_de_senha(db_session)
    assert len(operacoes) == 1
    assert operacoes[0].id_user == test_user.id
    assert operacoes[0].id_aluno is None
    assert SENHA_ATUAL not in operacoes[0].descricao
    assert NOVA_SENHA not in operacoes[0].descricao


def test_administrador_tambem_troca_a_propria_senha(client, db_session):
    admin = Usuario(
        nome="Coordenação",
        email="coordenacao@estacaovida.org.br",
        senha_hash=get_password_hash(SENHA_ATUAL),
        is_Admin=True,
        ativo=True,
    )
    db_session.add(admin)
    db_session.commit()

    assert _redefinir(client, admin).status_code == 204
    assert verify_password(NOVA_SENHA, _hash_no_banco(db_session, admin))


def test_senha_atual_incorreta_retorna_400_com_codigo_e_nao_altera(client, db_session, test_user):
    hash_antes = test_user.senha_hash

    resposta = _redefinir(client, test_user, senha_atual="Errada@123")

    # 400, e não 401: no frontend, um 401 encerra a sessão e volta para o login.
    assert resposta.status_code == 400
    assert resposta.json()["detail"] == {"code": "CREDENCIAIS_INVALIDAS", "message": "Senha atual incorreta."}
    assert _hash_no_banco(db_session, test_user) == hash_antes
    assert _operacoes_de_senha(db_session) == []


@pytest.mark.parametrize(
    "nova_senha",
    [
        "Curta@1",  # menos de 8 caracteres
        "SemEspecial123",  # sem caractere especial
        "sem-numero-aqui",  # sem número
        "12345678@#",  # sem letra
        "Aa1@" + "é" * 40,  # mais de 72 bytes
    ],
)
def test_nova_senha_fora_do_padrao_retorna_422_e_nao_altera(client, db_session, test_user, nova_senha):
    hash_antes = test_user.senha_hash

    resposta = _redefinir(client, test_user, nova_senha=nova_senha)

    assert resposta.status_code == 422
    assert "nova_senha" in str(resposta.json()["detail"])
    assert _hash_no_banco(db_session, test_user) == hash_antes


def test_nova_senha_igual_a_atual_retorna_422_com_codigo(client, db_session, test_user):
    resposta = _redefinir(client, test_user, nova_senha=SENHA_ATUAL)

    assert resposta.status_code == 422
    assert resposta.json()["detail"] == {
        "code": "SENHA_IGUAL_ATUAL",
        "message": "A nova senha deve ser diferente da senha atual.",
    }
    assert _operacoes_de_senha(db_session) == []


@pytest.mark.parametrize("corpo", [{}, {"nova_senha": NOVA_SENHA}, {"senha_atual": SENHA_ATUAL}, {"senha_atual": "", "nova_senha": NOVA_SENHA}])
def test_campos_obrigatorios_ausentes_retornam_422(client, test_user, corpo):
    assert client.put(URL, json=corpo, headers=cabecalhos(test_user)).status_code == 422


def test_sem_token_retorna_401(client):
    assert client.put(URL, json={"senha_atual": SENHA_ATUAL, "nova_senha": NOVA_SENHA}).status_code == 401


def test_usuario_inativo_nao_troca_a_senha(client, db_session, inactive_user):
    hash_antes = inactive_user.senha_hash

    resposta = _redefinir(client, inactive_user)

    assert resposta.status_code == 403
    assert _hash_no_banco(db_session, inactive_user) == hash_antes


def test_troca_so_a_senha_de_quem_esta_logado(client, db_session, test_user, inactive_user):
    hash_do_outro = inactive_user.senha_hash

    assert _redefinir(client, test_user).status_code == 204
    assert _hash_no_banco(db_session, inactive_user) == hash_do_outro


def test_falha_de_banco_retorna_503_e_mantem_a_senha(client_real, db_real):
    usuario = criar_usuario(db_real)
    hash_antes = usuario.senha_hash

    with patch.object(db_real, "commit", side_effect=OperationalError("UPDATE", {}, Exception("conexão perdida"))):
        resposta = _redefinir(client_real, usuario)

    assert resposta.status_code == 503
    assert resposta.json()["detail"] == "Não foi possível salvar. Tente novamente."
    assert _hash_no_banco(db_real, usuario) == hash_antes
    assert _operacoes_de_senha(db_real) == []
    assert _login(client_real, usuario.email, SENHA_ATUAL).status_code == 200
