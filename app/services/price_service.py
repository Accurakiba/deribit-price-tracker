import time
import asyncio
from sqlalchemy.orm import Session

from app.integrations.deribit_client import DeribitClient
from app.crud.prices import create_price

ALLOWED_TICKERS = {"btc_usd", "eth_usd"}


def fetch_index_price(ticker: str) -> float:
    t = ticker.lower()
    if ticker not in ALLOWED_TICKERS:
        raise ValueError(f"Unsupported ticker: {ticker}")

    return asyncio.run(DeribitClient().get_index_price(t))


def fetch_and_store_price(db: Session, ticker: str) -> None:
    price = fetch_index_price(ticker)
    ts_unix = int(time.time())
    create_price(db, ticker=ticker, price=price, ts_unix=ts_unix)
