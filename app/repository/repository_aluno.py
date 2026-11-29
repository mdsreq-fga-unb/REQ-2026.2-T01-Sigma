"""Acesso ao banco para o cadastro do card do aluno e visão geral (UC04 / issue #108).

Este módulo não faz `commit`: a transação é controlada pelo service (FE04).
"""
from sqlalchemy import exists, func, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models.aluno import Aluno, StatusAluno
from app.models.etapa import Etapa
from app.models.ficha_socioeco import FichaSocioeconomica
from app.models.matricula import Matricula
from app.models.ops import Operacao
from app.models.pessoa import Pessoa
from app.models.requerimento_matricula import RequerimentoMatricula
from app.models.responsavel import Responsavel
from app.models.termo_saida import TermoSaida
from app.models.turma import Turma
from app.models.user import Usuario
from app.repository.repository_historico import TIPOS_FORA_DO_HISTORICO
from app.repository.repository_matricula import id_possivel


def existe_aluno_com_cpf(db: Session, cpf: str) -> bool:
    return db.scalar(select(exists().where(Aluno.cpf == cpf))) or False


def existe_aluno_com_nis(db: Session, nis: str) -> bool:
    return db.scalar(select(exists().where(Aluno.nis == nis))) or False


def buscar_aluno(db: Session, id_aluno: int) -> Aluno | None:
    """Aluno simples (para inativar/reativar o card)."""
    if not id_possivel(id_aluno):
        return None
    return db.get(Aluno, id_aluno)


def buscar_etapa_por_id(db: Session, id_etapa: int) -> Etapa | None:
    if not id_possivel(id_etapa):
        return None
    return db.get(Etapa, id_etapa)


def buscar_responsavel_por_cpf(db: Session, cpf: str) -> Responsavel | None:
    consulta = (
        select(Responsavel)
        .join(Pessoa, Responsavel.id_pessoa == Pessoa.id)
        .where(Pessoa.cpf == cpf)
    )
    return db.scalars(consulta).first()


def buscar_pessoa_por_id(db: Session, id_pessoa: int) -> Pessoa | None:
    return db.get(Pessoa, id_pessoa)


def buscar_aluno_visao_geral(db: Session, id_aluno: int) -> Aluno | None:
    """Carrega o aluno com responsável, turma/etapa, matrículas e todas as 5 fichas."""
    if not id_possivel(id_aluno):
        return None
    consulta = (
        select(Aluno)
        .where(Aluno.id == id_aluno)
        .options(
            joinedload(Aluno.responsavel),
            joinedload(Aluno.turma).joinedload(Turma.etapa),
            joinedload(Aluno.documentacao_civil),
            selectinload(Aluno.matriculas).joinedload(Matricula.etapa),
            selectinload(Aluno.matriculas)
            .joinedload(Matricula.requerimento)
            .joinedload(RequerimentoMatricula.saude),
            selectinload(Aluno.matriculas)
            .joinedload(Matricula.ficha_socioeconomica)
            .selectinload(FichaSocioeconomica.familiares),
            selectinload(Aluno.matriculas).joinedload(Matricula.termo_imagem),
            selectinload(Aluno.matriculas)
            .joinedload(Matricula.termo_saida)
            .selectinload(TermoSaida.pessoas_autorizadas),
            selectinload(Aluno.matriculas).joinedload(Matricula.termo_compromisso),
        )
    )
    return db.scalars(consulta).unique().first()


def buscar_ultima_edicao(db: Session, id_aluno: int) -> tuple[Operacao, Usuario] | None:
    """Operação mais recente do histórico do aluno (sem exportação de PDF nem consulta): é a
    primeira linha de `GET /alunos/{id}/historico`."""
    consulta = (
        select(Operacao, Usuario)
        .join(Usuario, Operacao.id_user == Usuario.id)
        .where(Operacao.id_aluno == id_aluno, Operacao.tipo.not_in(TIPOS_FORA_DO_HISTORICO))
        .order_by(Operacao.data_op.desc(), Operacao.id.desc())
        .limit(1)
    )
    row = db.execute(consulta).first()
    return (row[0], row[1]) if row is not None else None


# ---------------------------------------------------------------------------
# Alocação de alunos em turmas (UC07)
# ---------------------------------------------------------------------------


def buscar_aluno_para_alocacao(db: Session, id_aluno: int) -> Aluno | None:
    """Aluno com bloqueio de linha (FOR UPDATE), até o commit/rollback do service.

    Sem carregamentos aninhados: o PostgreSQL não aceita FOR UPDATE no lado opcional de um
    LEFT JOIN, que o joinedload cria. `populate_existing` garante valores atuais após o bloqueio.
    """
    if not id_possivel(id_aluno):
        return None
    consulta = (
        select(Aluno)
        .where(Aluno.id == id_aluno)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    return db.scalars(consulta).first()


def buscar_turma_para_alocacao(db: Session, id_turma: int) -> Turma | None:
    """Turma com bloqueio de linha (FOR UPDATE), para a checagem de status não ficar desatualizada."""
    if not id_possivel(id_turma):
        return None
    consulta = (
        select(Turma)
        .where(Turma.id == id_turma)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    return db.scalars(consulta).first()


def _tem_unaccent(db: Session) -> bool:
    """PostgreSQL tem `unaccent` (criado pela migration); o SQLite dos testes não."""
    try:
        return db.get_bind().dialect.name == "postgresql"
    except Exception:  # pragma: no cover - sessão sem bind
        return False


def _condicoes_busca_alunos(
    busca: str | None,
    status: StatusAluno | None,
    id_turma: int | None,
    usa_unaccent: bool = True,
) -> list:
    condicoes = []
    termo = (busca or "").strip()
    if termo:
        # Escapa os curingas do LIKE: "%" e "_" digitados pelo usuário são texto comum.
        escapado = termo.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        # RF21: a busca de alunos ignora maiúsculas, minúsculas e acentos. Comparar nome x termo
        # normalizados (`unaccent`) em vez de usar `unaccent` no padrão do LIKE mantém o escape
        # de "%" e "_" funcionando.
        if usa_unaccent:
            condicoes.append(
                func.unaccent(func.lower(Aluno.nome)).like(func.unaccent(f"%{escapado}%"), escape="\\")
            )
        else:
            # Banco sem `unaccent` (SQLite dos testes): ao menos ignora maiúsculas/minúsculas.
            condicoes.append(Aluno.nome.ilike(f"%{escapado}%", escape="\\"))
    if status is not None:
        condicoes.append(Aluno.status == status)
    if id_turma is not None:
        condicoes.append(Aluno.turma_id == id_turma)
    return condicoes


def contar_alunos(db: Session) -> int:
    """Total de cards cadastrados, sem filtros (cabeçalho da lista de alunos)."""
    return db.scalar(select(func.count(Aluno.id))) or 0


def listar_alunos(
    db: Session,
    busca: str | None,
    status: StatusAluno | None,
    id_turma: int | None,
    pagina: int | None = None,
    tamanho: int | None = None,
) -> tuple[list[Aluno], int]:
    """Alunos (ordenados por nome e id) e o total com os mesmos filtros.

    Carrega o necessário para montar o status do card de cada item. Sem `pagina` e `tamanho`,
    devolve todos os que combinam com os filtros. Não valida a paginação: isso é da rota.
    """
    condicoes = _condicoes_busca_alunos(busca, status, id_turma, usa_unaccent=_tem_unaccent(db))

    total = db.scalar(select(func.count(Aluno.id)).where(*condicoes)) or 0

    consulta = (
        select(Aluno)
        .where(*condicoes)
        .order_by(Aluno.nome, Aluno.id)
        .options(
            joinedload(Aluno.turma),
            selectinload(Aluno.matriculas).joinedload(Matricula.etapa),
            selectinload(Aluno.matriculas)
            .joinedload(Matricula.requerimento)
            .joinedload(RequerimentoMatricula.saude),
            selectinload(Aluno.matriculas)
            .joinedload(Matricula.ficha_socioeconomica)
            .selectinload(FichaSocioeconomica.familiares),
            selectinload(Aluno.matriculas).joinedload(Matricula.termo_imagem),
            selectinload(Aluno.matriculas)
            .joinedload(Matricula.termo_saida)
            .selectinload(TermoSaida.pessoas_autorizadas),
            selectinload(Aluno.matriculas).joinedload(Matricula.termo_compromisso),
        )
    )
    if pagina is not None and tamanho is not None:
        consulta = consulta.offset((pagina - 1) * tamanho).limit(tamanho)
    alunos = list(db.scalars(consulta).unique().all())
    return alunos, total


def contar_alunos(db: Session) -> int:
    """Quantidade total de cards, sem filtros (subtotal exibido no cabeçalho da lista)."""
    return db.scalar(select(func.count(Aluno.id))) or 0
