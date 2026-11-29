"""Lista de alunos (UC08 / RF21 / issue #136): filtro pelo status do card (RN03) e total de cards."""
from unittest.mock import patch

from sqlalchemy.exc import OperationalError

from app.models.aluno import StatusAluno
from app.models.matricula import Matricula
from tests.fixtures_termos import CPF_VALIDO, OUTRO_CPF_VALIDO, cabecalhos
from tests.test_aluno_card import _preencher_todas_fichas
from tests.test_alocacao_turma import (
    CPF_QUARTO,
    CPF_TERCEIRO,
    _alocar,
    _atualizar_aluno,
    _cadastrar,
    _etapa,
    _turma,
)


def _cenario(client, db, headers) -> dict[str, dict]:
    """Um card de cada status: Ana ATIVO, Bruno e Carla PENDENTE, Davi INATIVO."""
    etapa = _etapa(db)
    turma = _turma(db, etapa)
    ana = _cadastrar(client, headers, etapa.id, CPF_VALIDO, "Ana Beatriz de Souza")
    bruno = _cadastrar(client, headers, etapa.id, OUTRO_CPF_VALIDO, "Bruno Lima")
    carla = _cadastrar(client, headers, etapa.id, CPF_TERCEIRO, "Carla Mendes")
    davi = _cadastrar(client, headers, etapa.id, CPF_QUARTO, "Davi Rocha")

    _preencher_todas_fichas(db, db.get(Matricula, ana["id_matricula"]))
    assert _alocar(client, headers, ana["id_aluno"], turma.id).json()["status"] == "ATIVO"
    # Bruno tem turma, mas não tem as fichas: continua PENDENTE.
    assert _alocar(client, headers, bruno["id_aluno"], turma.id).status_code == 200
    _atualizar_aluno(db, davi["id_aluno"], status=StatusAluno.INATIVO)
    return {"ana": ana, "bruno": bruno, "carla": carla, "davi": davi, "turma": turma}


def _nomes(resposta) -> list[str]:
    assert resposta.status_code == 200, resposta.text
    return [item["nome"] for item in resposta.json()["itens"]]


def test_lista_sem_filtros_traz_todos_em_ordem_de_nome_com_o_status_de_cada_card(client, db_session, test_user):
    headers = cabecalhos(test_user)
    _cenario(client, db_session, headers)

    resposta = client.get("/alunos", headers=headers)

    corpo = resposta.json()
    assert _nomes(resposta) == ["Ana Beatriz de Souza", "Bruno Lima", "Carla Mendes", "Davi Rocha"]
    assert [item["status"] for item in corpo["itens"]] == ["ATIVO", "PENDENTE", "PENDENTE", "INATIVO"]
    assert corpo["total"] == 4
    assert corpo["total_cadastrados"] == 4


def test_filtro_pendente_traz_so_cards_pendentes(client, db_session, test_user):
    headers = cabecalhos(test_user)
    _cenario(client, db_session, headers)

    resposta = client.get("/alunos", params={"status": "PENDENTE"}, headers=headers)

    assert _nomes(resposta) == ["Bruno Lima", "Carla Mendes"]
    assert resposta.json()["total"] == 2


def test_filtro_ativo_nao_traz_card_pendente_nem_inativo(client, db_session, test_user):
    headers = cabecalhos(test_user)
    _cenario(client, db_session, headers)

    resposta = client.get("/alunos", params={"status": "ATIVO"}, headers=headers)

    assert _nomes(resposta) == ["Ana Beatriz de Souza"]
    assert resposta.json()["total"] == 1
    assert resposta.json()["itens"][0]["status"] == "ATIVO"


def test_filtro_inativo_traz_so_card_inativo(client, db_session, test_user):
    headers = cabecalhos(test_user)
    _cenario(client, db_session, headers)

    resposta = client.get("/alunos", params={"status": "INATIVO"}, headers=headers)

    assert _nomes(resposta) == ["Davi Rocha"]


def test_filtro_aceita_minusculas_e_recusa_valor_desconhecido(client, db_session, test_user):
    headers = cabecalhos(test_user)
    _cenario(client, db_session, headers)

    assert _nomes(client.get("/alunos", params={"status": "pendente"}, headers=headers)) == ["Bruno Lima", "Carla Mendes"]
    assert client.get("/alunos", params={"status": "MATRICULADO"}, headers=headers).status_code == 422


def test_filtro_de_status_combina_com_turma_e_busca(client, db_session, test_user):
    headers = cabecalhos(test_user)
    cenario = _cenario(client, db_session, headers)

    por_turma = client.get("/alunos", params={"status": "PENDENTE", "id_turma": cenario["turma"].id}, headers=headers)
    por_nome = client.get("/alunos", params={"status": "PENDENTE", "busca": "carla"}, headers=headers)

    assert _nomes(por_turma) == ["Bruno Lima"]
    assert _nomes(por_nome) == ["Carla Mendes"]


def test_paginacao_do_filtro_calculado_conta_so_os_que_combinam(client, db_session, test_user):
    headers = cabecalhos(test_user)
    _cenario(client, db_session, headers)

    pagina_1 = client.get("/alunos", params={"status": "PENDENTE", "pagina": 1, "tamanho": 1}, headers=headers)
    pagina_2 = client.get("/alunos", params={"status": "PENDENTE", "pagina": 2, "tamanho": 1}, headers=headers)
    pagina_3 = client.get("/alunos", params={"status": "PENDENTE", "pagina": 3, "tamanho": 1}, headers=headers)

    assert _nomes(pagina_1) == ["Bruno Lima"]
    assert _nomes(pagina_2) == ["Carla Mendes"]
    assert _nomes(pagina_3) == []
    assert pagina_3.json()["total"] == 2


def test_total_cadastrados_ignora_os_filtros(client, db_session, test_user):
    headers = cabecalhos(test_user)
    _cenario(client, db_session, headers)

    resposta = client.get("/alunos", params={"busca": "zzzz", "status": "ATIVO"}, headers=headers)

    assert resposta.json()["total"] == 0
    assert resposta.json()["total_cadastrados"] == 4


def test_lista_vazia_sem_nenhum_card(client, test_user):
    resposta = client.get("/alunos", headers=cabecalhos(test_user))

    assert resposta.status_code == 200
    assert resposta.json() == {"itens": [], "total": 0, "total_cadastrados": 0, "pagina": 1, "tamanho": 20}


def test_falha_de_banco_na_lista_retorna_503(client, test_user):
    with patch(
        "app.repository.repository_aluno.contar_alunos",
        side_effect=OperationalError("SELECT", {}, Exception("conexão perdida")),
    ):
        resposta = client.get("/alunos", headers=cabecalhos(test_user))

    assert resposta.status_code == 503
    assert resposta.json()["detail"] == "Não foi possível conectar ao servidor. Tente novamente mais tarde."
