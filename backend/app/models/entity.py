"""DocumentEntity model — extracted structured data from AI/parsers."""

import uuid

from sqlalchemy import ForeignKey, Integer, Real, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin


class DocumentEntity(Base, UUIDMixin):
    """Extracted entity from a document (invoice number, amount, date, etc.)."""

    __tablename__ = "document_entities"

    document_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True
    )
    entity_type: Mapped[str] = mapped_column(String(50), nullable=False)
    entity_key: Mapped[str] = mapped_column(String(100), nullable=False)
    entity_value: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_parser: Mapped[str | None] = mapped_column(String(50), nullable=True)
    source_page: Mapped[int | None] = mapped_column(Integer, nullable=True)
    confidence: Mapped[float | None] = mapped_column(Real, nullable=True)
    raw_data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    # Relationships
    document = relationship("Document", back_populates="entities")
