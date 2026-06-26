"""Workspace model — multi-tenant container."""

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class Workspace(Base, UUIDMixin, TimestampMixin):
    """Tenant workspace that contains users and documents."""

    __tablename__ = "workspaces"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    settings: Mapped[dict] = mapped_column(JSONB, default=dict)
    default_ocr_lang: Mapped[str] = mapped_column(String(20), default="vie+eng")
    timezone: Mapped[str] = mapped_column(String(50), default="Asia/Ho_Chi_Minh")

    # Relationships
    users = relationship("User", back_populates="workspace", lazy="selectin")
    documents = relationship("Document", back_populates="workspace", lazy="noload")
