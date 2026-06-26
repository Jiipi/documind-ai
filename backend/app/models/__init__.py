"""Models package — import all models for Alembic auto-discovery."""

from app.models.base import Base
from app.models.workspace import Workspace
from app.models.user import User
from app.models.document import Document, DocumentFile, DocumentPage
from app.models.entity import DocumentEntity
from app.models.tag import Tag, document_tags
from app.models.reminder import DocumentReminder
from app.models.acl import DocumentACL
from app.models.search import SearchChunk
from app.models.chat import ChatSession, ChatMessage
from app.models.audit import AuditLog

__all__ = [
    "Base",
    "Workspace",
    "User",
    "Document",
    "DocumentFile",
    "DocumentPage",
    "DocumentEntity",
    "Tag",
    "document_tags",
    "DocumentReminder",
    "DocumentACL",
    "SearchChunk",
    "ChatSession",
    "ChatMessage",
    "AuditLog",
]
