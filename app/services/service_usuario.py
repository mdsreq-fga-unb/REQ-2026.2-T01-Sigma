from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.models.user import Usuario
from app.models.ops import Operacao, Tipo
from app.repository import repository_usuario
from app.schemas.schema_usuario import UsuarioCreate
from app.core.exceptions import EmailJaCadastradoError, SenhaAtualIncorretaError
from app.core.security import get_password_hash, verify_password
from datetime import datetime,timedelta,timezone

def _get_utc_now() -> datetime:
    return datetime.now(timezone.utc)



def criar_usuario(db:Session,dados:UsuarioCreate, admin:Usuario) -> Usuario:
    now =_get_utc_now()
    senha_hash = get_password_hash(dados.senha)

    email = dados.email.lower().strip()
    if repository_usuario.busca_por_email(db,email):
        raise EmailJaCadastradoError()

    usuario = Usuario(
        nome=dados.nome,
        email=email,
        is_Admin=dados.administrador,
        senha_hash=senha_hash,
        
    )
    try:
        repository_usuario.criar_usuario_padrao(db,usuario=usuario)
        db.add(Operacao(
            id_user=admin.id,
            id_aluno = None,
            descricao=f'Cadastro de usuario id={usuario.id}, Nome={usuario.nome}',
            tipo= Tipo.CADASTRO_USUARIO,
            data_op = now
        ))
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise 
    db.refresh(usuario)
    return usuario


def redefinir_senha(db: Session, usuario: Usuario, senha_atual: str, nova_senha: str) -> None:
    """RF09 / UC02: troca a senha do próprio usuário autenticado.

    Confere a senha atual (401 se não conferir) e grava o novo hash junto com a operação de
    auditoria, na mesma transação.
    """
    if not verify_password(senha_atual, usuario.senha_hash):
        raise SenhaAtualIncorretaError()

    usuario.senha_hash = get_password_hash(nova_senha)
    db.add(Operacao(
        id_user=usuario.id,
        id_aluno=None,
        descricao=f"Redefinição de senha do usuário id={usuario.id}",
        tipo=Tipo.REDEFINICAO_SENHA,
        data_op=_get_utc_now(),
    ))
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    db.refresh(usuario)