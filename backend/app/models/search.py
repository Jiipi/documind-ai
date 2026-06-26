"""SearchChunk model — vector embeddings for RAG retrieval."""

import uuid

from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin

# Note: pgvector column type will be handled via raw SQL in migrations
# since SQLAlchemy pgvector integration requires the pgvector package


class SearchChunk(Base, UUIDMixin):
    """Text chunk with vector embedding for semantic search and RAG."""

    __tablename__ = "search_chunks"

    document_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True
    )
    workspace_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), nullable=False, index=True
    )
    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), nullable=False
    )
    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False)
    chunk_text: Mapped[str] = mapped_column(Text, nullable=False)
    # embedding column added via Alembic migration with pgvector type
    classification: Mapped[str | None] = mapped_column(String(50), nullable=True)
    acl_metadata: Mapped[dict] = mapped_column(JSONB, default=dict)

    # Relationships
    document = relationship("Document")
