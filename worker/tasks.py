from celery import shared_task

from app.db.session import SessionLocal
from app.services.price_service import fetch_and_store_price

TICKERS = ("btc_usd", "eth_usd")


@shared_task(name="fetch_prices")
def fetch_prices() -> dict:
    db = SessionLocal()
    try:
        for ticker in TICKERS:
            fetch_and_store_price(db, ticker)
        return {"status": "ok", "tickers": list(TICKERS)}
    finally:
        db.close()
