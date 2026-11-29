"""Schemas dos documentos digitais do card do aluno (UC05)."""
from datetime import date, datetime

from pydantic import BaseModel, field_serializer

from app.core.tempo import para_sao_paulo


class DocumentoAnexadoResponse(BaseModel):
    """Metadados de um PDF anexado (nunca expõe o caminho interno no servidor)."""

    id: str
    tipo: str
    nomeArquivo: str
    anexadoEm: datetime

    @field_serializer("anexadoEm")
    def serializa_anexado_em(self, valor: datetime):
        return para_sao_paulo(valor)


class DocumentosAlunoResponse(BaseModel):
    """Lista de documentos anexados e data do aceite do termo de compromisso."""

    itens: list[DocumentoAnexadoResponse]
    dataAceiteCompromisso: date | None = None
