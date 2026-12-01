import re

from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.core.exceptions import EmailJaCadastradoError
from sqlalchemy.exc import IntegrityError 

from app.models.ops import Operacao, Tipo
from app.models.user import Usuario

_PADRAO_ID_CADASTRO = re.compile(r"Cadastro de usuario id=(\d+)")

def busca_por_email(db:Session, email_usuario:str):

    temp=select(Usuario).where(

        Usuario.email== email_usuario.lower()
    )
    return db.scalar(temp)

def criar_usuario_padrao(db:Session, usuario:Usuario):
    db.add(usuario)
    try:
        db.flush()
    except IntegrityError as e:
        db.rollback()
        raise EmailJaCadastradoError() from e


def listar_usuarios(db: Session, offset: int, limite: int):
    total = db.scalar(select(func.count()).select_from(Usuario))
    itens = db.scalars(
        select(Usuario).order_by(Usuario.id).offset(offset).limit(limite)
    ).all()
    return itens, total


def mapa_criadores_usuarios(db: Session, ids_usuarios: list[int]) -> dict[int, str]:
    """Retorna `{id_usuario_criado: nome_do_admin}` a partir das operações `CADASTRO_USUARIO`."""
    alvos = set(ids_usuarios)
    if not alvos:
        return {}

    registros = db.execute(
        select(Operacao.descricao, Usuario.nome)
        .join(Usuario, Operacao.id_user == Usuario.id)
        .where(Operacao.tipo == Tipo.CADASTRO_USUARIO)
        .order_by(Operacao.id.asc())
    ).all()

    criadores: dict[int, str] = {}
    for descricao, nome_admin in registros:
        match = _PADRAO_ID_CADASTRO.search(descricao or "")
        if not match:
            continue
        id_criado = int(match.group(1))
        if id_criado in alvos:
            criadores[id_criado] = nome_admin
    return criadores


def obter_criador_usuario(db: Session, id_usuario: int) -> str | None:
    """Retorna o nome do administrador que cadastrou o usuário, se registrado em `Operacao`."""
    return mapa_criadores_usuarios(db, [id_usuario]).get(id_usuario)
