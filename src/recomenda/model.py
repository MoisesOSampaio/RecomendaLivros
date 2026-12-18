from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.usuarios.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.usuarios.model import Usuarios

class Recomendacao(Base):
    __tablename__ = "recomendacoes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True,autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    livro_id: Mapped[str] = mapped_column(String(50), nullable=False)

    usuario: Mapped["Usuarios"] = relationship("Usuarios", back_populates="recomendacoes")