"""Reminder schemas."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ReminderCreate(BaseModel):
    document_id: UUID
    reminder_type: str = Field(default="expiry", max_length=30)
    remind_at: datetime
    channel: str = Field(default="in_app", pattern="^(in_app|email|telegram)$")
    message: str | None = Field(None, max_length=1000)


class ReminderUpdate(BaseModel):
    remind_at: datetime | None = None
    channel: str | None = None
    status: str | None = None
    message: str | None = None


class ReminderResponse(BaseModel):
    id: UUID
    document_id: UUID
    reminder_type: str
    remind_at: datetime
    channel: str
    status: str
    message: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
