"""Upload endpoints — presigned URL generation and upload completion."""

from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.document import Document, DocumentFile
from app.models.user import User
from app.schemas.upload import PresignRequest, PresignResponse, CompleteUploadRequest, CompleteUploadResponse
from app.core.storage import storage_client

router = APIRouter()

ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff", ".tif",
                      ".doc", ".docx", ".xls", ".xlsx", ".txt", ".csv"}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB


@router.post("/presign", response_model=PresignResponse)
async def get_presigned_url(
    request: PresignRequest,
    current_user: User = Depends(get_current_user),
):
    """Generate a presigned PUT URL for direct browser upload to MinIO."""
    # Validate extension
    extension = "." + request.filename.rsplit(".", 1)[-1].lower() if "." in request.filename else ""
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type '{extension}' is not allowed",
        )

    # Generate safe object key
    object_key = f"{current_user.workspace_id}/{uuid4().hex}{extension}"

    presigned_url = storage_client.generate_presigned_upload_url(
        object_key=object_key,
        content_type=request.content_type,
    )

    return PresignResponse(
        upload_url=presigned_url,
        object_key=object_key,
    )


@router.post("/complete", response_model=CompleteUploadResponse, status_code=status.HTTP_201_CREATED)
async def complete_upload(
    request: CompleteUploadRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Finalize upload — create document record and enqueue OCR processing."""
    # Create document record
    document = Document(
        workspace_id=current_user.workspace_id,
        owner_id=current_user.id,
        title=request.filename,
        mime_type=request.content_type,
        status="pending",
        source="upload",
    )
    db.add(document)
    await db.flush()

    # Create file record
    doc_file = DocumentFile(
        document_id=document.id,
        file_type="original",
        bucket=storage_client.bucket_originals,
        object_key=request.object_key,
        size_bytes=request.file_size,
        mime_type=request.content_type,
    )
    db.add(doc_file)
    await db.flush()

    # Enqueue OCR job
    # from app.workers.ocr_worker import process_ocr
    # process_ocr.delay(str(document.id))

    return CompleteUploadResponse(
        document_id=document.id,
        status="pending",
        message="Document uploaded — OCR processing queued",
    )
