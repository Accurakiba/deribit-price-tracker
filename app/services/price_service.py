import time
import requests
from sqlalchemy.orm import Session

from app.crud.prices import create_price

DERIBIT_URL = "https://www.deribit.com/api/v2/public/get_index_price"
ALLOWED_TICKERS = {"btc_usd", "eth_usd"}


def fetch_index_price(ticker: str) -> float:
    if ticker not in ALLOWED_TICKERS:
        raise ValueError(f"Unsupported ticker: {ticker}")

    r = requests.get(DERIBIT_URL, params={"index_name": ticker}, timeout=10)
    r.raise_for_status()
    data = r.json()
    return float(data["result"]["index_price"])


def fetch_and_store_price(db: Session, ticker: str) -> None:
    price = fetch_index_price(ticker)
    ts_unix = int(time.time())
    create_price(db, ticker=ticker, price=price, ts_unix=ts_unix)
