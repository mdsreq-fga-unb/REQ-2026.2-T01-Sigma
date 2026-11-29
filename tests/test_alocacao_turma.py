"""Testes da alocação de alunos em turmas (UC07 / FP01 / FA02 / RF13) e da busca de alunos (RF21)."""
from unittest.mock import patch

import pytest
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from app.models.aluno import Aluno, StatusAluno
from app.models.etapa import Etapa
from app.models.matricula import Matricula
from app.models.turma import StatusTurma, Turma, Turno
from tests.fixtures_termos import (  # noqa: F401
    CPF_VALIDO,
    OUTRO_CPF_VALIDO,
    auth_real,
    cabecalhos,
    client_real,
    db_real,
)
from tests.test_aluno_card import _preencher_todas_fichas

CPF_TERCEIRO = "12345678909"
CPF_QUARTO = "98765432100"

MSG_TURMA_INATIVA = "Não é possível alocar o aluno em uma turma inativa."
MSG_OUTRA_ETAPA = "A turma escolhida não pertence à etapa do aluno."
MSG_JA_ALOCADO = "O campo 'transferir' precisa estar como true para prosseguir com essa ação"
MSG_CARD_INATIVO = "Matrícula inativa não pode ser editada."
MSG_ALUNO_NAO_ENCONTRADO = "Aluno não encontrado."
MSG_TURMA_NAO_ENCONTRADA = "Turma não encontrada."
MSG_FALHA_ALOCACAO = "Não foi possível concluir a alocação. Tente novamente."


# ---------------------------------------------------------------------------
# Apoio
# ---------------------------------------------------------------------------


def _etapa(db, nome: str = "Maternal I") -> Etapa:
    etapa = Etapa(nome=nome)
    db.add(etapa)
    db.commit()
    db.refresh(etapa)
    return etapa


def _turma(db, etapa: Etapa, nome: str = "Turma A", status: StatusTurma = StatusTurma.ATIVO) -> Turma:
    turma = Turma(nome=nome, turno=Turno.INTEGRAL, status=status, id_etapa=etapa.id)
    db.add(turma)
    db.commit()
    db.refresh(turma)
    return turma


def _payload(id_etapa: int, cpf: str, nome: str) -> dict:
    return {
        "aluno": {
            "nome": nome,
            "data_nasc": "2022-05-10",
            "sexo": "FEMININO",
            "cpf": cpf,
            "uf": "DF",
            "nacionalidade": "Brasileira",
        },
        "responsavel": {"nome": "Maria das Graças Souza", "parentesco": "Mãe"},
        "matricula": {"id_etapa": id_etapa, "ano": 2026, "data_matricula": "2026-02-02"},
    }


def _cadastrar(client, headers: dict, id_etapa: int, cpf: str = CPF_VALIDO, nome: str = "Ana Beatriz de Souza") -> dict:
    resposta = client.post("/alunos", json=_payload(id_etapa, cpf, nome), headers=headers)
    assert resposta.status_code == 201, resposta.text
    return resposta.json()


def _alocar(client, headers: dict, id_aluno: int, id_turma: int, **extra):
    return client.patch(f"/alunos/{id_aluno}/turma", json={"id_turma": id_turma, **extra}, headers=headers)


def _aluno_no_banco(db, id_aluno: int) -> Aluno:
    db.expire_all()
    return db.get(Aluno, id_aluno)


def _atualizar_aluno(db, id_aluno: int, **campos) -> None:
    aluno = db.get(Aluno, id_aluno)
    for campo, valor in campos.items():
        setattr(aluno, campo, valor)
    db.commit()


# ---------------------------------------------------------------------------
# Autenticação
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("metodo,url", [("get", "/alunos"), ("patch", "/alunos/1/turma")])
def test_rotas_de_alocacao_e_busca_exigem_autenticacao(client, metodo, url):
    assert getattr(client, metodo)(url).status_code == 401


def test_usuario_inativo_recebe_403_na_alocacao(client, inactive_user):
    resposta = _alocar(client, cabecalhos(inactive_user), 1, 1)
    assert resposta.status_code == 403


# ---------------------------------------------------------------------------
# Corpo da requisição
# ---------------------------------------------------------------------------


def test_corpo_sem_id_turma_retorna_422(client, test_user):
    resposta = client.patch("/alunos/1/turma", json={"transferir": False}, headers=cabecalhos(test_user))
    assert resposta.status_code == 422


def test_corpo_com_campo_extra_retorna_422(client, test_user):
    resposta = client.patch("/alunos/1/turma", json={"id_turma": 1, "campo_extra": 2}, headers=cabecalhos(test_user))
    assert resposta.status_code == 422


# ---------------------------------------------------------------------------
# Regras de alocação (ordem da issue)
# ---------------------------------------------------------------------------


def test_alocar_aluno_sem_turma_em_turma_ativa_da_mesma_etapa(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    turma = _turma(db_session, etapa)
    aluno = _cadastrar(client, headers, etapa.id)

    resposta = _alocar(client, headers, aluno["id_aluno"], turma.id, transferir=False)

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["turma"]["id"] == turma.id
    assert corpo["turma"]["nome"] == "Turma A"
    assert _aluno_no_banco(db_session, aluno["id_aluno"]).turma_id == turma.id


def test_alocacao_com_cinco_fichas_completas_deixa_o_card_ativo(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    turma = _turma(db_session, etapa)
    aluno = _cadastrar(client, headers, etapa.id)
    matricula = db_session.get(Matricula, aluno["id_matricula"])
    _preencher_todas_fichas(db_session, matricula)

    resposta = _alocar(client, headers, aluno["id_aluno"], turma.id)

    assert resposta.status_code == 200
    assert resposta.json()["status"] == "ATIVO"


def test_aluno_inexistente_retorna_404(client, db_session, test_user):
    etapa = _etapa(db_session)
    turma = _turma(db_session, etapa)

    resposta = _alocar(client, cabecalhos(test_user), 999999, turma.id)

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == MSG_ALUNO_NAO_ENCONTRADO


def test_turma_inexistente_retorna_404(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    aluno = _cadastrar(client, headers, etapa.id)

    resposta = _alocar(client, headers, aluno["id_aluno"], 999999)

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == MSG_TURMA_NAO_ENCONTRADA


def test_aluno_inativo_retorna_409_e_nao_altera_a_turma(client_real, db_real, auth_real):
    headers = auth_real
    etapa = _etapa(db_real)
    turma = _turma(db_real, etapa)
    aluno = _cadastrar(client_real, headers, etapa.id)
    _atualizar_aluno(db_real, aluno["id_aluno"], status=StatusAluno.INATIVO)

    resposta = _alocar(client_real, headers, aluno["id_aluno"], turma.id)

    assert resposta.status_code == 409
    assert resposta.json()["detail"] == MSG_CARD_INATIVO
    assert _aluno_no_banco(db_real, aluno["id_aluno"]).turma_id is None


def test_turma_inativa_retorna_409_e_nao_altera_o_aluno(client_real, db_real, auth_real):
    headers = auth_real
    etapa = _etapa(db_real)
    turma = _turma(db_real, etapa, status=StatusTurma.INATIVO)
    aluno = _cadastrar(client_real, headers, etapa.id)

    resposta = _alocar(client_real, headers, aluno["id_aluno"], turma.id)

    assert resposta.status_code == 409
    assert resposta.json()["detail"] == MSG_TURMA_INATIVA
    assert _aluno_no_banco(db_real, aluno["id_aluno"]).turma_id is None


def test_turma_de_outra_etapa_retorna_422_e_nao_altera_o_aluno(client_real, db_real, auth_real):
    headers = auth_real
    etapa_aluno = _etapa(db_real, "Maternal I")
    etapa_turma = _etapa(db_real, "Maternal II")
    turma = _turma(db_real, etapa_turma)
    aluno = _cadastrar(client_real, headers, etapa_aluno.id)

    resposta = _alocar(client_real, headers, aluno["id_aluno"], turma.id)

    assert resposta.status_code == 422
    assert resposta.json()["detail"] == MSG_OUTRA_ETAPA
    assert _aluno_no_banco(db_real, aluno["id_aluno"]).turma_id is None


# ---------------------------------------------------------------------------
# Transferência (FA02 / RN08)
# ---------------------------------------------------------------------------


def test_aluno_com_turma_recusa_troca_sem_transferir_e_mantem_a_atual(client_real, db_real, auth_real):
    headers = auth_real
    etapa = _etapa(db_real)
    turma_a = _turma(db_real, etapa, "Turma A")
    turma_b = _turma(db_real, etapa, "Turma B")
    aluno = _cadastrar(client_real, headers, etapa.id)
    assert _alocar(client_real, headers, aluno["id_aluno"], turma_a.id).status_code == 200

    resposta = _alocar(client_real, headers, aluno["id_aluno"], turma_b.id, transferir=False)

    assert resposta.status_code == 409
    assert resposta.json()["detail"] == MSG_JA_ALOCADO
    assert _aluno_no_banco(db_real, aluno["id_aluno"]).turma_id == turma_a.id


def test_transferir_true_troca_para_a_nova_turma(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    turma_a = _turma(db_session, etapa, "Turma A")
    turma_b = _turma(db_session, etapa, "Turma B")
    aluno = _cadastrar(client, headers, etapa.id)
    assert _alocar(client, headers, aluno["id_aluno"], turma_a.id).status_code == 200

    resposta = _alocar(client, headers, aluno["id_aluno"], turma_b.id, transferir=True)

    assert resposta.status_code == 200
    assert resposta.json()["turma"]["id"] == turma_b.id
    assert _aluno_no_banco(db_session, aluno["id_aluno"]).turma_id == turma_b.id


def test_mesma_turma_retorna_200_sem_alterar_nada(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    turma_a = _turma(db_session, etapa, "Turma A")
    aluno = _cadastrar(client, headers, etapa.id)
    assert _alocar(client, headers, aluno["id_aluno"], turma_a.id).status_code == 200

    resposta = _alocar(client, headers, aluno["id_aluno"], turma_a.id, transferir=False)

    assert resposta.status_code == 200
    assert _aluno_no_banco(db_session, aluno["id_aluno"]).turma_id == turma_a.id


# ---------------------------------------------------------------------------
# Falha de banco (DoR06): rollback e 503
# ---------------------------------------------------------------------------


def test_falha_no_commit_retorna_503_e_aluno_mantem_a_turma_anterior(client_real, db_real, auth_real):  # noqa: F811
    etapa = _etapa(db_real)
    turma_a = _turma(db_real, etapa, "Turma A")
    turma_b = _turma(db_real, etapa, "Turma B")
    aluno = _cadastrar(client_real, auth_real, etapa.id)
    assert _alocar(client_real, auth_real, aluno["id_aluno"], turma_a.id).status_code == 200

    falha = OperationalError("UPDATE", {}, Exception("queda"))
    with patch.object(Session, "commit", side_effect=falha):
        resposta = _alocar(client_real, auth_real, aluno["id_aluno"], turma_b.id, transferir=True)

    assert resposta.status_code == 503
    assert resposta.json()["detail"] == MSG_FALHA_ALOCACAO
    assert _aluno_no_banco(db_real, aluno["id_aluno"]).turma_id == turma_a.id


# ---------------------------------------------------------------------------
# Busca de alunos (GET /alunos, RF21)
# ---------------------------------------------------------------------------


def test_busca_sem_resultado_retorna_200_com_lista_vazia(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    _cadastrar(client, headers, etapa.id)

    resposta = client.get("/alunos", params={"busca": "zzzz"}, headers=headers)

    assert resposta.status_code == 200
    assert resposta.json() == {"itens": [], "total": 0, "total_cadastrados": 1, "pagina": 1, "tamanho": 20}


def test_busca_por_nome_parcial_ignora_maiusculas(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    _cadastrar(client, headers, etapa.id, CPF_VALIDO, "Ana Beatriz de Souza")
    _cadastrar(client, headers, etapa.id, OUTRO_CPF_VALIDO, "Pedro Henrique Lima")

    resposta = client.get("/alunos", params={"busca": "BEATRIZ"}, headers=headers)

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["total"] == 1
    assert corpo["itens"][0]["nome"] == "Ana Beatriz de Souza"
    assert corpo["itens"][0]["status"] == "PENDENTE"
    assert corpo["itens"][0]["turma"] is None


def test_busca_pagina_os_resultados(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    _cadastrar(client, headers, etapa.id, CPF_VALIDO, "Ana Aline")
    _cadastrar(client, headers, etapa.id, OUTRO_CPF_VALIDO, "Ana Beatriz")
    _cadastrar(client, headers, etapa.id, CPF_TERCEIRO, "Ana Carolina")

    resposta = client.get("/alunos", params={"busca": "Ana", "pagina": 2, "tamanho": 2}, headers=headers)

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["total"] == 3
    assert corpo["pagina"] == 2
    assert corpo["tamanho"] == 2
    assert [item["nome"] for item in corpo["itens"]] == ["Ana Carolina"]


def test_busca_filtra_por_status(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    _cadastrar(client, headers, etapa.id, CPF_VALIDO, "Ana Beatriz de Souza")
    pedro = _cadastrar(client, headers, etapa.id, OUTRO_CPF_VALIDO, "Pedro Henrique Lima")
    _atualizar_aluno(db_session, pedro["id_aluno"], status=StatusAluno.INATIVO)

    resposta = client.get("/alunos", params={"status": "inativo"}, headers=headers)

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["total"] == 1
    assert corpo["itens"][0]["nome"] == "Pedro Henrique Lima"
    assert corpo["itens"][0]["status"] == "INATIVO"


def test_busca_filtra_por_turma(client, db_session, test_user):
    headers = cabecalhos(test_user)
    etapa = _etapa(db_session)
    turma = _turma(db_session, etapa)
    ana = _cadastrar(client, headers, etapa.id, CPF_VALIDO, "Ana Beatriz de Souza")
    _cadastrar(client, headers, etapa.id, OUTRO_CPF_VALIDO, "Pedro Henrique Lima")
    _atualizar_aluno(db_session, ana["id_aluno"], turma_id=turma.id)

    resposta = client.get("/alunos", params={"id_turma": turma.id}, headers=headers)

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["total"] == 1
    assert corpo["itens"][0]["nome"] == "Ana Beatriz de Souza"
    assert corpo["itens"][0]["turma"]["id"] == turma.id


def test_busca_recusa_paginacao_invalida(client, db_session, test_user):
    headers = cabecalhos(test_user)
    assert client.get("/alunos", params={"pagina": 0}, headers=headers).status_code == 422
    assert client.get("/alunos", params={"tamanho": 101}, headers=headers).status_code == 422
