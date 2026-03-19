from workers.celery import celery_app


@celery_app.task(name="workers.publisher_worker.publish_scheduled")
def publish_scheduled():
    return {"status": "completed", "published": 0}


@celery_app.task(name="workers.publisher_worker.publish_single")
def publish_single(publish_id: str):
    return {"status": "completed", "publish_id": publish_id}
