"""Reminder endpoints — CRUD for document reminders."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.reminder import DocumentReminder
from app.models.user import User
from app.schemas.reminder import ReminderCreate, ReminderResponse, ReminderUpdate

router = APIRouter()


@router.get("", response_model=list[ReminderResponse])
async def list_reminders(
    status_filter: str | None = Query(None, alias="status"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List reminders for the current user."""
    query = select(DocumentReminder).where(DocumentReminder.user_id == current_user.id)
    if status_filter:
        query = query.where(DocumentReminder.status == status_filter)
    query = query.order_by(DocumentReminder.remind_at.asc())

    result = await db.execute(query)
    return [ReminderResponse.model_validate(r) for r in result.scalars().all()]


@router.post("", response_model=ReminderResponse, status_code=status.HTTP_201_CREATED)
async def create_reminder(
    request: ReminderCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Create a new reminder for a document."""
    reminder = DocumentReminder(
        document_id=request.document_id,
        user_id=current_user.id,
        reminder_type=request.reminder_type,
        remind_at=request.remind_at,
        channel=request.channel,
        message=request.message,
    )
    db.add(reminder)
    await db.flush()
    return ReminderResponse.model_validate(reminder)


@router.patch("/{reminder_id}", response_model=ReminderResponse)
async def update_reminder(
    reminder_id: UUID,
    update: ReminderUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Update a reminder."""
    result = await db.execute(
        select(DocumentReminder).where(
            DocumentReminder.id == reminder_id,
            DocumentReminder.user_id == current_user.id,
        )
    )
    reminder = result.scalar_one_or_none()
    if not reminder:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found")

    for field, value in update.model_dump(exclude_unset=True).items():
        setattr(reminder, field, value)

    await db.flush()
    return ReminderResponse.model_validate(reminder)


@router.delete("/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_reminder(
    reminder_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Delete a reminder."""
    result = await db.execute(
        select(DocumentReminder).where(
            DocumentReminder.id == reminder_id,
            DocumentReminder.user_id == current_user.id,
        )
    )
    reminder = result.scalar_one_or_none()
    if not reminder:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found")
    await db.delete(reminder)
