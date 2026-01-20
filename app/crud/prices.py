from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.price import Price


def create_price(db: Session, *, ticker: str, price: float, ts_unix: int) -> Price:
    obj = Price(ticker=ticker, price=price, ts_unix=ts_unix)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all_by_ticker(db: Session, *, ticker: str) -> list[Price]:
    stmt = select(Price).where(Price.ticker == ticker).order_by(Price.ts_unix.asc())
    return list(db.scalars(stmt).all())

def get_last_by_ticker(db: Session, *, ticker: str) -> Price | None:
    stmt = (
        select(Price)
        .where(Price.ticker == ticker)
        .order_by(Price.ts_unix.desc())
        .limit(1)
    )
    return db.scalars(stmt).first()

def get_by_ticker_and_range(db: Session, *, ticker: str, from_ts: int, to_ts: int) -> list[Price]:
    stmt = (
        select(Price)
        .where(Price.ticker == ticker, Price.ts_unix >= from_ts, Price.ts_unix <= to_ts)
        .order_by(Price.ts_unix.asc())
    )
    return list(db.scalars(stmt).all())