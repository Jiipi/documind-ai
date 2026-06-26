"""DocumentACL model — object-level access control."""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class DocumentACL(Base, UUIDMixin, TimestampMixin):
    """Access control entry granting a user specific permissions on a document."""

    __tablename__ = "document_acl"

    document_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True
    )
    grantee_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True
    )
    grantee_type: Mapped[str] = mapped_column(String(10), default="user")
    permission_level: Mapped[str] = mapped_column(String(20), default="viewer")
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    # Relationships
    document = relationship("Document")
    grantee = relationship("User")
