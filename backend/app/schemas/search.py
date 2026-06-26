"""Search schemas."""

from uuid import UUID

from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str
    search_type: str = "fulltext"
    page: int = 1
    page_size: int = 20


class SearchResult(BaseModel):
    id: UUID
    title: str
    document_type: str | None = None
    status: str
    score: float
    match_type: str


class SearchResponse(BaseModel):
    data: list[SearchResult]
    meta: dict
