"""DocumentReminder model — scheduled notifications for document deadlines."""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class DocumentReminder(Base, UUIDMixin, TimestampMixin):
    """Reminder linked to a document with configurable channel and timing."""

    __tablename__ = "document_reminders"

    document_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False
    )
    reminder_type: Mapped[str] = mapped_column(String(30), default="expiry")
    remind_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    channel: Mapped[str] = mapped_column(String(20), default="in_app")
    status: Mapped[str] = mapped_column(String(20), default="scheduled")
    message: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    document = relationship("Document", back_populates="reminders")
    user = relationship("User")
