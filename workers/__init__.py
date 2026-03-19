from workers.celery import celery_app
from workers import scraper_worker, processor_worker, publisher_worker

__all__ = ["celery_app"]
