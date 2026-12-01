"""Testes das rotas que ligam o frontend ao backend (UC02).

Cobrem o endpoint de redefinir a senha do próprio usuário consumido pelo frontend.
"""
from app.core.security import verify_password
from tests.fixtures_termos import cabecalhos


# ---------- UC02: redefinir a senha do próprio usuário ----------


def test_redefinir_senha_troca_o_hash(client, test_user):
    resposta = client.put(
        "/usuarios/redefinir-senha",
        json={"senha_atual": "Senha@123", "nova_senha": "Nova@1234"},
        headers=cabecalhos(test_user),
    )

    assert resposta.status_code == 204
    assert verify_password("Nova@1234", test_user.senha_hash)


def test_redefinir_senha_com_senha_atual_errada_retorna_401(client, test_user):
    resposta = client.put(
        "/usuarios/redefinir-senha",
        json={"senha_atual": "Errada@123", "nova_senha": "Nova@1234"},
        headers=cabecalhos(test_user),
    )

    assert resposta.status_code == 401
    assert resposta.json()["detail"]["code"] == "CREDENCIAIS_INVALIDAS"


def test_redefinir_senha_fora_do_padrao_retorna_422(client, test_user):
    resposta = client.put(
        "/usuarios/redefinir-senha",
        json={"senha_atual": "Senha@123", "nova_senha": "senhafraca"},
        headers=cabecalhos(test_user),
    )

    assert resposta.status_code == 422
