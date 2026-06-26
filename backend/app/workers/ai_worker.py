"""AI extraction worker — structured data extraction from OCR text."""

import logging

from app.workers.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, name="ai.extract", max_retries=3, default_retry_delay=30)
def extract_entities(self, document_id: str):
    """
    AI extraction pipeline:
    1. Load OCR text from database
    2. Classify document type (rules → ML → LLM)
    3. Run specialized parser (Document AI) or LLM structured extraction
    4. Quality gate — check confidence, cross-validate
    5. Save entities to database
    6. Enqueue indexing job
    """
    try:
        logger.info("Starting AI extraction for document %s", document_id)

        # TODO: Phase 2 implementation

        logger.info("AI extraction completed for document %s", document_id)

    except Exception as exc:
        logger.error("AI extraction failed for document %s: %s", document_id, exc)
        self.retry(exc=exc)
