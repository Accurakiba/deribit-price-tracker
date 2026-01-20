from celery import Celery
from app.config import settings
from worker.beat_schedule import beat_schedule


celery_app = Celery(
    "worker",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.beat_schedule = beat_schedule

celery_app.conf.update(
    timezone="UTC",
    enable_utc=True,
)

celery_app.autodiscover_tasks(["worker"])
