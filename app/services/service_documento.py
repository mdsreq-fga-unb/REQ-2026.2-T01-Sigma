"""Regras de negócio e armazenamento seguro de documentos digitais em PDF (UC05)."""
import logging
import re
import unicodedata
import uuid
from pathlib import Path
from urllib.parse import quote

from fastapi import UploadFile
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import (
    AlunoNaoEncontradoError,
    ArquivoIndisponivelError,
    ArquivoMuitoGrandeError,
    DadosInvalidosError,
    DocumentoNaoEncontradoError,
    DuplicidadeError,
    FalhaAoSalvarError,
    FormatoArquivoInvalidoError,
    ServidorIndisponivelError,
)
from app.models.documento import Documento, TipoDocumento
from app.models.matricula import Matricula
from app.models.ops import Operacao, Tipo
from app.models.user import Usuario
from app.repository import repository_documento
from app.services import service_aluno, service_status_matricula
from app.schemas.documento import DocumentoAnexadoResponse, DocumentosAlunoResponse

logger = logging.getLogger(__name__)

ORDEM_TIPOS_DOCUMENTO: tuple[TipoDocumento, ...] = (
    TipoDocumento.CERTIDAO_NASCIMENTO,
    TipoDocumento.COMPROVANTE_RESIDENCIA,
    TipoDocumento.FOTO_3X4,
    TipoDocumento.CARTAO_VACINA,
    TipoDocumento.HISTORICO_ESCOLAR,
    TipoDocumento.REQUERIMENTO_ASSINADO,
    TipoDocumento.SOCIOECONOMICA_ASSINADA,
    TipoDocumento.USO_IMAGEM_ASSINADO,
    TipoDocumento.SAIDA_ASSINADO,
    TipoDocumento.COMPROMISSO_ASSINADO,
)
_POSICAO_TIPO = {tipo: idx for idx, tipo in enumerate(ORDEM_TIPOS_DOCUMENTO)}

ROTULOS_TIPO_DOCUMENTO: dict[TipoDocumento, str] = {
    TipoDocumento.CERTIDAO_NASCIMENTO: "Certidão de nascimento",
    TipoDocumento.COMPROVANTE_RESIDENCIA: "Comprovante de residência",
    TipoDocumento.FOTO_3X4: "2 fotos 3×4",
    TipoDocumento.CARTAO_VACINA: "Cartão de vacina",
    TipoDocumento.HISTORICO_ESCOLAR: "Histórico escolar",
    TipoDocumento.REQUERIMENTO_ASSINADO: "Requerimento de matrícula (assinado)",
    TipoDocumento.SOCIOECONOMICA_ASSINADA: "Ficha socioeconômica (assinada)",
    TipoDocumento.USO_IMAGEM_ASSINADO: "Uso de imagem (assinado)",
    TipoDocumento.SAIDA_ASSINADO: "Saída do aluno (assinado)",
    TipoDocumento.COMPROMISSO_ASSINADO: "Compromisso escolar (assinado)",
}


def _diretorio_upload() -> Path:
    base = Path(settings.upload_dir).resolve()
    base.mkdir(parents=True, exist_ok=True)
    return base


def _caminho_seguro(nome_armazenado: str) -> Path:
    base = _diretorio_upload()
    alvo = (base / nome_armazenado).resolve()
    if not alvo.is_relative_to(base):
        raise ArquivoIndisponivelError()
    return alvo


def _sanitizar_nome_arquivo(nome: str | None) -> str:
    apenas_nome = (nome or "").replace("\\", "/").split("/")[-1]
    limpo = re.sub(r"[\x00-\x1f\x7f]+", "", apenas_nome).strip()
    if not limpo:
        return "documento.pdf"
    if not limpo.lower().endswith(".pdf"):
        limpo = f"{limpo}.pdf"
    if len(limpo) > 255:
        limpo = f"{limpo[:251]}.pdf"
    return limpo


def _normalizar_tipo(texto: str) -> str:
    """Ignora maiúsculas, acentos, pontuação e espaços extras: "Cartão de Vacina" vira "cartao de vacina"."""
    sem_acento = unicodedata.normalize("NFKD", texto.replace("×", "x"))
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^0-9a-z]+", " ", sem_acento.casefold()).split())


# Cada tipo é aceito pelo código (CARTAO_VACINA), pelo nome da tela (Cartão de vacina), pelo
# nome da tela sem o "(assinado)" (Requerimento de matrícula) ou pelo valor gravado no banco.
_TIPO_POR_NOME: dict[str, TipoDocumento] = {
    _normalizar_tipo(nome): tipo
    for tipo in TipoDocumento
    for nome in (
        tipo.name,
        ROTULOS_TIPO_DOCUMENTO[tipo],
        re.sub(r"\(.*?\)", "", ROTULOS_TIPO_DOCUMENTO[tipo]),
        tipo.value,
    )
}


def _parse_tipo_documento(valor: str) -> TipoDocumento:
    tipo = _TIPO_POR_NOME.get(_normalizar_tipo(valor or ""))
    if tipo is None:
        opcoes = "; ".join(ROTULOS_TIPO_DOCUMENTO[t] for t in ORDEM_TIPOS_DOCUMENTO)
        raise DadosInvalidosError([
            {"type": "value_error", "loc": ["body", "tipo"], "msg": f"Tipo de documento inválido. Use um destes: {opcoes}."}
        ])
    return tipo


# Os leitores de PDF aceitam o cabeçalho "%PDF-" em qualquer ponto dos primeiros 1024 bytes.
# Alguns sistemas que emitem documentos põem bytes antes dele (ex.: BOM ou quebra de linha).
_JANELA_CABECALHO_PDF = 1024


def _eh_pdf(conteudo: bytes) -> bool:
    """RN05: confere o conteúdo, não a extensão nem o tipo informado pelo navegador."""
    return b"%PDF-" in conteudo[:_JANELA_CABECALHO_PDF]


async def _ler_e_validar_pdf(arquivo: UploadFile) -> tuple[bytes, str]:
    limite_bytes = settings.max_upload_size_mb * 1024 * 1024
    conteudo = await arquivo.read(limite_bytes + 1)
    if len(conteudo) > limite_bytes:
        raise ArquivoMuitoGrandeError(
            f"O arquivo excede o limite máximo de {settings.max_upload_size_mb} MB."
        )
    if not _eh_pdf(conteudo):
        raise FormatoArquivoInvalidoError()
    return conteudo, _sanitizar_nome_arquivo(arquivo.filename)


def _gravar_arquivo_disco(conteudo: bytes) -> str:
    nome_armazenado = f"{uuid.uuid4().hex}.pdf"
    destino = _caminho_seguro(nome_armazenado)
    try:
        destino.write_bytes(conteudo)
    except OSError as exc:
        logger.error("Falha ao gravar documento no armazenamento: %s", type(exc).__name__)
        raise FalhaAoSalvarError() from exc
    return nome_armazenado


def _remover_arquivo_disco(nome_armazenado: str) -> None:
    try:
        _caminho_seguro(nome_armazenado).unlink(missing_ok=True)
    except (OSError, ArquivoIndisponivelError) as exc:
        logger.warning("Não foi possível remover arquivo obsoleto: %s", type(exc).__name__)


def _obter_aluno_e_matricula(db: Session, id_aluno: int):
    aluno = repository_documento.buscar_aluno_com_documentos(db, id_aluno)
    if aluno is None:
        raise AlunoNaoEncontradoError()
    matricula = service_aluno._selecionar_matricula(aluno)
    if matricula is None:
        raise AlunoNaoEncontradoError("Matrícula do aluno não encontrada.")
    return aluno, matricula


def _montar_resposta(matricula: Matricula, documentos: list[Documento]) -> DocumentosAlunoResponse:
    ordenados = sorted(documentos, key=lambda doc: _POSICAO_TIPO.get(doc.tipo, 999))
    itens = [
        DocumentoAnexadoResponse(
            id=str(doc.id),
            tipo=doc.tipo.name,
            nomeArquivo=doc.nome,
            anexadoEm=doc.updated_at or doc.created_at,
        )
        for doc in ordenados
    ]
    compromisso = matricula.termo_compromisso
    data_aceite = (
        compromisso.data_assinatura
        if compromisso is not None and compromisso.assinatura and compromisso.data_assinatura is not None
        else None
    )
    return DocumentosAlunoResponse(itens=itens, dataAceiteCompromisso=data_aceite)


def listar_documentos(db: Session, id_aluno: int) -> DocumentosAlunoResponse:
    try:
        _aluno, matricula = _obter_aluno_e_matricula(db, id_aluno)
        return _montar_resposta(matricula, list(matricula.documentos))
    except AlunoNaoEncontradoError:
        raise
    except SQLAlchemyError as exc:
        logger.error("Falha ao listar documentos do aluno: %s", type(exc).__name__)
        raise ServidorIndisponivelError() from exc


async def anexar_documento(
    db: Session,
    id_aluno: int,
    tipo_raw: str,
    arquivo: UploadFile,
    usuario: Usuario,
) -> DocumentosAlunoResponse:
    tipo_enum = _parse_tipo_documento(tipo_raw)
    try:
        aluno, matricula = _obter_aluno_e_matricula(db, id_aluno)
        service_status_matricula.garantir_editavel(matricula)
        if repository_documento.buscar_documento_por_tipo(db, matricula.id, tipo_enum) is not None:
            raise DuplicidadeError(
                f'Já existe um arquivo de "{ROTULOS_TIPO_DOCUMENTO[tipo_enum]}". Use a substituição para trocá-lo.'
            )
    except (AlunoNaoEncontradoError, DuplicidadeError):
        raise
    except SQLAlchemyError as exc:
        logger.error("Falha ao validar anexação de documento: %s", type(exc).__name__)
        raise ServidorIndisponivelError() from exc

    conteudo, nome_sanitizado = await _ler_e_validar_pdf(arquivo)
    nome_armazenado = _gravar_arquivo_disco(conteudo)

    novo_doc = Documento(
        nome=nome_sanitizado,
        tipo=tipo_enum,
        caminho_arquivo=nome_armazenado,
        id_matricula=matricula.id,
    )
    rotulo_tipo = ROTULOS_TIPO_DOCUMENTO[tipo_enum]
    operacao = Operacao(
        id_user=usuario.id,
        id_aluno=aluno.id,
        tipo=Tipo.ANEXACAO_DOCUMENTO,
        descricao=f"Anexação de documento: {rotulo_tipo}",
        alteracoes=[
            {
                "ficha": "Documentos",
                "campo": rotulo_tipo,
                "valor_anterior": None,
                "valor_novo": nome_sanitizado,
                "sensivel": False,
            }
        ],
    )

    try:
        db.add(novo_doc)
        db.add(operacao)
        db.commit()
        db.refresh(matricula)
    except SQLAlchemyError as exc:
        db.rollback()
        _remover_arquivo_disco(nome_armazenado)
        logger.error("Falha ao salvar anexo no banco: %s", type(exc).__name__)
        raise FalhaAoSalvarError() from exc

    return _montar_resposta(matricula, list(matricula.documentos))


async def substituir_documento(
    db: Session,
    id_aluno: int,
    id_doc: int,
    arquivo: UploadFile,
    usuario: Usuario,
) -> DocumentosAlunoResponse:
    try:
        aluno, matricula = _obter_aluno_e_matricula(db, id_aluno)
        documento = repository_documento.buscar_documento_da_matricula(db, matricula.id, id_doc)
        if documento is None:
            raise DocumentoNaoEncontradoError()
        service_status_matricula.garantir_editavel(matricula)
    except (AlunoNaoEncontradoError, DocumentoNaoEncontradoError):
        raise
    except SQLAlchemyError as exc:
        logger.error("Falha ao localizar documento para substituição: %s", type(exc).__name__)
        raise ServidorIndisponivelError() from exc

    conteudo, nome_sanitizado = await _ler_e_validar_pdf(arquivo)
    novo_armazenado = _gravar_arquivo_disco(conteudo)

    nome_anterior = documento.nome
    armazenado_anterior = documento.caminho_arquivo
    valor_novo_hist = f"{nome_sanitizado} (novo arquivo)" if nome_sanitizado == nome_anterior else nome_sanitizado
    rotulo_tipo = ROTULOS_TIPO_DOCUMENTO.get(documento.tipo, documento.tipo.name)

    documento.nome = nome_sanitizado
    documento.caminho_arquivo = novo_armazenado
    operacao = Operacao(
        id_user=usuario.id,
        id_aluno=aluno.id,
        tipo=Tipo.SUBSTITUICAO_DOCUMENTO,
        descricao=f"Substituição de documento: {rotulo_tipo}",
        alteracoes=[
            {
                "ficha": "Documentos",
                "campo": rotulo_tipo,
                "valor_anterior": nome_anterior,
                "valor_novo": valor_novo_hist,
                "sensivel": False,
            }
        ],
    )

    try:
        db.add(operacao)
        db.commit()
        db.refresh(matricula)
    except SQLAlchemyError as exc:
        db.rollback()
        _remover_arquivo_disco(novo_armazenado)
        logger.error("Falha ao salvar substituição no banco: %s", type(exc).__name__)
        raise FalhaAoSalvarError() from exc

    if armazenado_anterior != novo_armazenado:
        _remover_arquivo_disco(armazenado_anterior)

    return _montar_resposta(matricula, list(matricula.documentos))


def obter_arquivo_documento(db: Session, id_aluno: int, id_doc: int) -> tuple[bytes, str]:
    try:
        _aluno, matricula = _obter_aluno_e_matricula(db, id_aluno)
        documento = repository_documento.buscar_documento_da_matricula(db, matricula.id, id_doc)
        if documento is None:
            raise DocumentoNaoEncontradoError()
    except (AlunoNaoEncontradoError, DocumentoNaoEncontradoError):
        raise
    except SQLAlchemyError as exc:
        logger.error("Falha ao consultar documento para download: %s", type(exc).__name__)
        raise ServidorIndisponivelError() from exc

    caminho = _caminho_seguro(documento.caminho_arquivo)
    if not caminho.is_file():
        raise ArquivoIndisponivelError()
    try:
        return caminho.read_bytes(), documento.nome
    except OSError as exc:
        logger.error("Falha ao ler arquivo do armazenamento: %s", type(exc).__name__)
        raise ArquivoIndisponivelError() from exc


def content_disposition_anexo(nome_arquivo: str) -> str:
    ascii_fallback = nome_arquivo.encode("ascii", "ignore").decode("ascii").replace('"', "") or "documento.pdf"
    utf8_nome = quote(nome_arquivo, safe="")
    return f"attachment; filename=\"{ascii_fallback}\"; filename*=UTF-8''{utf8_nome}"
