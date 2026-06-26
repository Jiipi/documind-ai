"""Indexing worker — FTS and vector embedding generation."""

import logging

from app.workers.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, name="indexing.update", max_retries=2, default_retry_delay=30)
def update_search_index(self, document_id: str):
    """
    Indexing pipeline:
    1. Load document text
    2. Update PostgreSQL full-text search vector
    3. Chunk text for vector embeddings
    4. Generate embeddings via OpenAI/Ollama
    5. Store chunks + vectors in search_chunks table
    """
    try:
        logger.info("Starting indexing for document %s", document_id)

        # TODO: Phase 2 implementation

        logger.info("Indexing completed for document %s", document_id)

    except Exception as exc:
        logger.error("Indexing failed for document %s: %s", document_id, exc)
        self.retry(exc=exc)
