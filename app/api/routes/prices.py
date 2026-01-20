from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.deps import get_db
from app.api.validators import validate_ticker
from app.crud.prices import get_all_by_ticker, get_last_by_ticker, get_by_ticker_and_range
from app.schemas.price import PriceOut

router = APIRouter(prefix="/prices", tags=["prices"])


@router.get("", response_model=list[PriceOut])
def prices_all(
    ticker: str = Query(...),
    db: Session = Depends(get_db),
):
    ticker = validate_ticker(ticker)
    return get_all_by_ticker(db, ticker=ticker)


@router.get("/last", response_model=PriceOut)
def prices_last(
    ticker: str = Query(...),
    db: Session = Depends(get_db),
):
    ticker = validate_ticker(ticker)
    obj = get_last_by_ticker(db, ticker=ticker)
    if obj is None:
        raise HTTPException(status_code=404, detail="No data for ticker")
    return obj


@router.get("/range", response_model=list[PriceOut])
def prices_range(
    ticker: str = Query(...),
    from_ts: int = Query(..., ge=0),
    to_ts: int = Query(..., ge=0),
    db: Session = Depends(get_db),
):
    ticker = validate_ticker(ticker)
    if from_ts > to_ts:
        raise HTTPException(status_code=422, detail="from_ts must be <= to_ts")
    return get_by_ticker_and_range(db, ticker=ticker, from_ts=from_ts, to_ts=to_ts)
