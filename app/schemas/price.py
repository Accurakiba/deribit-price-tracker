from pydantic import BaseModel

class PriceOut(BaseModel):
    id: int
    ticker: str
    price: float
    ts_unix: int

    class Config:
        from_attributes = True
