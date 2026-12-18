from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.usuarios.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.recomenda.model import Recomendacao

class Usuarios(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    senha: Mapped[str] = mapped_column(String(255), nullable=False)

    recomendacoes: Mapped[list["Recomendacao"]] = relationship("Recomendacao", back_populates="usuario")
    #