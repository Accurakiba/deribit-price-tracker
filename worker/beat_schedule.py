from celery.schedules import crontab

beat_schedule = {
    "fetch-prices-every-minute": {
        "task": "fetch_prices",
        "schedule": crontab(minute="*"),
    }
}
