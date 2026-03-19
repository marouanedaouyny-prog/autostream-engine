from workers.celery import celery_app


@celery_app.task(name="workers.processor_worker.process_pending")
def process_pending():
    return {"status": "completed", "processed": 0}


@celery_app.task(name="workers.processor_worker.process_content")
def process_content(content_id: str):
    from app.services.ai_engine import ai_engine

    return {"status": "completed", "content_id": content_id}
