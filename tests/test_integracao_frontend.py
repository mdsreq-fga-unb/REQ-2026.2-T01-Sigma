"""Testes das rotas que ligam o frontend ao backend (UC02/UC06).

Cobrem os endpoints que o frontend consome na integração:
reativar turma e redefinir a senha do próprio usuário.
"""
from app.core.security import verify_password
from app.models.turma import StatusTurma
from tests.fixtures_termos import cabecalhos, criar_aluno


# ---------- UC06: reativar turma ----------


def test_reativar_turma_inativa(client, db_session, test_user):
    aluno = criar_aluno(db_session)
    turma = aluno.turma
    turma.status = StatusTurma.INATIVO
    db_session.commit()

    resposta = client.patch(f"/turmas/{turma.id}/reativar", headers=cabecalhos(test_user))

    assert resposta.status_code == 200
    assert resposta.json()["status"] == "ATIVO"
    assert resposta.json()["etapa"]["id"] == turma.id_etapa


def test_reativar_turma_ja_ativa_retorna_409(client, db_session, test_user):
    aluno = criar_aluno(db_session)
    db_session.commit()

    resposta = client.patch(f"/turmas/{aluno.turma.id}/reativar", headers=cabecalhos(test_user))

    assert resposta.status_code == 409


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
