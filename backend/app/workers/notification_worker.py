"""Notification worker — email, Telegram, in-app notifications."""

import logging

from app.workers.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, name="notification.send", max_retries=3, default_retry_delay=60)
def send_notification(self, reminder_id: str, channel: str):
    """
    Send notification via specified channel:
    - in_app: Update reminder status (frontend polls)
    - email: Send via SMTP
    - telegram: Send via Telegram Bot API
    """
    try:
        logger.info("Sending %s notification for reminder %s", channel, reminder_id)

        # TODO: Phase 2 implementation

        logger.info("Notification sent for reminder %s", reminder_id)

    except Exception as exc:
        logger.error("Notification failed for reminder %s: %s", reminder_id, exc)
        self.retry(exc=exc)
