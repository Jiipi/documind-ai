"""Celery application instance and configuration."""

from celery import Celery

from app.config import settings

celery_app = Celery(
    "documind",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="Asia/Ho_Chi_Minh",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_routes={
        "app.workers.ocr_worker.*": {"queue": "ocr"},
        "app.workers.ai_worker.*": {"queue": "ai"},
        "app.workers.indexing_worker.*": {"queue": "indexing"},
        "app.workers.notification_worker.*": {"queue": "notification"},
    },
)

celery_app.autodiscover_tasks([
    "app.workers.ocr_worker",
    "app.workers.ai_worker",
    "app.workers.indexing_worker",
    "app.workers.notification_worker",
])
