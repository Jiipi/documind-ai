"""Document schemas — request/response models."""

from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class DocumentResponse(BaseModel):
    id: UUID
    title: str
    document_type: str | None = None
    status: str
    source: str
    mime_type: str | None = None
    language: str | None = None
    issued_at: date | None = None
    due_at: date | None = None
    expires_at: date | None = None
    vendor_name: str | None = None
    total_amount: Decimal | None = None
    currency: str | None = None
    ocr_confidence: float | None = None
    classifier_confidence: float | None = None
    needs_review: bool = False
    extracted_json: dict = {}
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DocumentListResponse(BaseModel):
    data: list[DocumentResponse]
    meta: dict


class DocumentUpdate(BaseModel):
    title: str | None = Field(None, max_length=500)
    document_type: str | None = Field(None, max_length=50)
    vendor_name: str | None = Field(None, max_length=255)
    issued_at: date | None = None
    due_at: date | None = None
    expires_at: date | None = None
    total_amount: Decimal | None = None
    currency: str | None = Field(None, max_length=3)
    needs_review: bool | None = None
