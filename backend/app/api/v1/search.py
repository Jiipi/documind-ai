"""Search endpoints — full-text, fuzzy, and semantic search."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.search import SearchRequest, SearchResponse, SearchResult

router = APIRouter()


@router.get("", response_model=SearchResponse)
async def search_documents(
    query: str = Query(..., min_length=1, max_length=500, alias="q"),
    search_type: str = Query("fulltext", regex="^(fulltext|fuzzy|semantic)$"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Search documents using full-text, fuzzy, or semantic search."""
    workspace_id = str(current_user.workspace_id)

    if search_type == "fulltext":
        results = await _fulltext_search(db, query, workspace_id, page, page_size)
    elif search_type == "fuzzy":
        results = await _fuzzy_search(db, query, workspace_id, page, page_size)
    else:
        results = await _semantic_search(db, query, workspace_id, page, page_size)

    return SearchResponse(data=results, meta={"query": query, "type": search_type, "page": page})


async def _fulltext_search(
    db: AsyncSession, query: str, workspace_id: str, page: int, page_size: int
) -> list[SearchResult]:
    """PostgreSQL full-text search with ranking."""
    sql = text("""
        SELECT id, title, document_type, status,
               ts_rank(search_vector, plainto_tsquery('simple', :query)) AS rank
        FROM documents
        WHERE search_vector @@ plainto_tsquery('simple', :query)
          AND workspace_id = :workspace_id
        ORDER BY rank DESC
        LIMIT :limit OFFSET :offset
    """)
    result = await db.execute(sql, {
        "query": query,
        "workspace_id": workspace_id,
        "limit": page_size,
        "offset": (page - 1) * page_size,
    })
    return [
        SearchResult(id=row.id, title=row.title, document_type=row.document_type,
                     status=row.status, score=row.rank, match_type="fulltext")
        for row in result.fetchall()
    ]


async def _fuzzy_search(
    db: AsyncSession, query: str, workspace_id: str, page: int, page_size: int
) -> list[SearchResult]:
    """Trigram-based fuzzy search for typo tolerance."""
    sql = text("""
        SELECT id, title, document_type, status,
               similarity(title, :query) AS sim
        FROM documents
        WHERE title % :query
          AND workspace_id = :workspace_id
        ORDER BY sim DESC
        LIMIT :limit OFFSET :offset
    """)
    result = await db.execute(sql, {
        "query": query,
        "workspace_id": workspace_id,
        "limit": page_size,
        "offset": (page - 1) * page_size,
    })
    return [
        SearchResult(id=row.id, title=row.title, document_type=row.document_type,
                     status=row.status, score=row.sim, match_type="fuzzy")
        for row in result.fetchall()
    ]


async def _semantic_search(
    db: AsyncSession, query: str, workspace_id: str, page: int, page_size: int
) -> list[SearchResult]:
    """Placeholder for pgvector semantic search — requires embedding generation."""
    # TODO: Phase 2 — generate query embedding and search via pgvector
    return []
