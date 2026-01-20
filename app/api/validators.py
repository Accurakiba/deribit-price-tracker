from fastapi import HTTPException
from app.constants import ALLOWED_TICKERS

def validate_ticker(ticker: str) -> str:
    t = ticker.lower()
    if t not in ALLOWED_TICKERS:
        raise HTTPException(status_code=422, detail=f"Unsupported ticker: {ticker}")
    return t
