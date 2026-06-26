"""OCR worker — processes documents through OCR pipeline."""

import logging

from app.workers.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, name="ocr.process", max_retries=3, default_retry_delay=60)
def process_ocr(self, document_id: str):
    """
    OCR processing pipeline:
    1. Download original file from MinIO
    2. Detect if born-digital (has text layer) or scanned
    3. Run OCRmyPDF with Tesseract (primary) or PaddleOCR (fallback)
    4. Generate PDF/A archive version
    5. Extract per-page text and images
    6. Update document record with OCR text and confidence
    7. Enqueue AI extraction job
    """
    try:
        logger.info("Starting OCR for document %s", document_id)

        # TODO: Phase 1 implementation
        # step 1: download from MinIO
        # step 2: detect text layer
        # step 3: run OCRmyPDF
        # step 4: upload PDF/A + page images
        # step 5: update DB
        # step 6: enqueue AI extraction

        logger.info("OCR completed for document %s", document_id)

    except Exception as exc:
        logger.error("OCR failed for document %s: %s", document_id, exc)
        self.retry(exc=exc)
