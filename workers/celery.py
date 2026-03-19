from celery import Celery
from celery.schedules import crontab

from app.core.config import settings

celery_app = Celery(
    "autostream",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=[
        "workers.scraper_worker",
        "workers.processor_worker",
        "workers.publisher_worker",
    ],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600,
    task_soft_time_limit=3000,
)

celery_app.conf.beat_schedule = {
    "scrape-tiktok-daily": {
        "task": "workers.scraper_worker.scrape_tiktok_trending",
        "schedule": crontab(hour="*/6"),
    },
    "scrape-instagram-daily": {
        "task": "workers.scraper_worker.scrape_instagram_trending",
        "schedule": crontab(hour="*/6"),
    },
    "process-pending-content": {
        "task": "workers.processor_worker.process_pending",
        "schedule": crontab(minute="*/15"),
    },
    "publish-scheduled": {
        "task": "workers.publisher_worker.publish_scheduled",
        "schedule": crontab(minute="*/5"),
    },
}
