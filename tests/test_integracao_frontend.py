"""Testes das rotas que ligam o frontend ao backend (UC02/UC04/UC06).

Cobrem os endpoints que o frontend consome na integração: inativar/reativar card do aluno,
reativar turma e redefinir a senha do próprio usuário.
"""
from app.core.security import verify_password
from app.models.ops import Operacao, Tipo
from app.models.turma import StatusTurma
from tests.fixtures_termos import cabecalhos, criar_aluno, criar_matricula


# ---------- UC04: inativar / reativar o card do aluno ----------


def test_inativar_card_aluno_marca_status_e_registra_historico(client, db_session, test_user):
    aluno = criar_aluno(db_session)
    criar_matricula(db_session, aluno)
    db_session.commit()

    resposta = client.patch(f"/alunos/{aluno.id}/inativar", headers=cabecalhos(test_user))

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["status"] == "INATIVO"
    assert corpo["id_aluno"] == aluno.id
    # Os dados do cadastro acompanham a visão geral (usados pelo card no frontend).
    assert corpo["sexo"] == "FEMININO"
    assert corpo["raca"] == "PARDO"

    operacao = (
        db_session.query(Operacao)
        .filter(Operacao.id_aluno == aluno.id, Operacao.tipo == Tipo.INATIVACAO_ALUNO)
        .one()
    )
    assert operacao.alteracoes[0]["campo"] == "Status"
    assert operacao.alteracoes[0]["valor_novo"] == "Inativo"


def test_inativar_card_ja_inativo_retorna_409_com_codigo(client, db_session, test_user):
    aluno = criar_aluno(db_session)
    criar_matricula(db_session, aluno)
    db_session.commit()
    headers = cabecalhos(test_user)

    assert client.patch(f"/alunos/{aluno.id}/inativar", headers=headers).status_code == 200
    resposta = client.patch(f"/alunos/{aluno.id}/inativar", headers=headers)

    assert resposta.status_code == 409
    assert resposta.json()["detail"]["code"] == "STATUS_INVALIDO"


def test_reativar_card_aluno_volta_a_ser_editavel(client, db_session, test_user):
    aluno = criar_aluno(db_session)
    criar_matricula(db_session, aluno)
    aluno.status = aluno.status.INATIVO
    db_session.commit()
    headers = cabecalhos(test_user)

    resposta = client.patch(f"/alunos/{aluno.id}/reativar", headers=headers)

    assert resposta.status_code == 200
    assert resposta.json()["status"] == "PENDENTE"  # fichas ainda incompletas (RN03)
    db_session.refresh(aluno)
    assert aluno.status.value == "ativo"


def test_inativar_card_inexistente_retorna_404(client, test_user):
    resposta = client.patch("/alunos/9999/inativar", headers=cabecalhos(test_user))
    assert resposta.status_code == 404


def test_inativar_card_sem_token_retorna_401(client, db_session):
    aluno = criar_aluno(db_session)
    db_session.commit()

    assert client.patch(f"/alunos/{aluno.id}/inativar").status_code == 401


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
