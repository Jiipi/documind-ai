"""Upload schemas — presigned URL and completion."""

from uuid import UUID

from pydantic import BaseModel, Field


class PresignRequest(BaseModel):
    filename: str = Field(max_length=500)
    content_type: str = Field(max_length=100)


class PresignResponse(BaseModel):
    upload_url: str
    object_key: str


class CompleteUploadRequest(BaseModel):
    object_key: str
    filename: str = Field(max_length=500)
    content_type: str = Field(max_length=100)
    file_size: int = Field(gt=0, le=50 * 1024 * 1024)


class CompleteUploadResponse(BaseModel):
    document_id: UUID
    status: str
    message: str
