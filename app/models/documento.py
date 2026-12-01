import enum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from .mixins import TimestampMixin

if TYPE_CHECKING:
    from .matricula import Matricula


class TipoDocumento(enum.Enum):
    FOTO_3X4 = "2 fotos 3x4"
    COMPROVANTE_RESIDENCIA = "comprovante de residencia"
    CERTIDAO_NASCIMENTO = "certidao de nascimento"
    HISTORICO_ESCOLAR = "historico escolar"
    CARTAO_VACINA = "cartão vacina"
    REQUERIMENTO_ASSINADO = "requerimento assinado"
    SOCIOECONOMICA_ASSINADA = "socioeconomica assinada"
    USO_IMAGEM_ASSINADO = "uso de imagem assinado"
    SAIDA_ASSINADO = "saida assinado"
    COMPROMISSO_ASSINADO = "compromisso assinado"


class Documento(TimestampMixin, Base):

    __tablename__ = "Documento"
    __table_args__ = (UniqueConstraint("id_matricula", "tipo", name="uq_documento_matricula_tipo"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(255))
    tipo: Mapped[TipoDocumento] = mapped_column(Enum(TipoDocumento, name="tipo_documento"))
    caminho_arquivo: Mapped[str] = mapped_column(String(500))
    id_matricula: Mapped[int] = mapped_column(ForeignKey("Matricula.id"))

    matricula: Mapped["Matricula"] = relationship(back_populates="documentos")
