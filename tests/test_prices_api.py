from sqlalchemy import text

def test_prices_requires_ticker(client): # Проверка обязательности ticker
    r = client.get("/prices")
    assert r.status_code == 422


def test_last_price_returns_latest(client, db_session): # Проверка возврата именно последней цены
    db_session.execute(text(
        "INSERT INTO prices (ticker, price, ts_unix) VALUES "
        "('btc_usd', 90000.0, 1000),"
        "('btc_usd', 91000.0, 2000),"
        "('eth_usd', 3000.0, 1500);"
    ))
    db_session.commit()

    r = client.get("/prices/last?ticker=btc_usd")
    assert r.status_code == 200

    data = r.json()
    assert data["ticker"] == "btc_usd"
    assert data["ts_unix"] == 2000
    assert float(data["price"]) == 91000.0


def test_range_invalid_dates(client): # Проверка корректности диапазона дат 
    r = client.get("/prices/range?ticker=btc_usd&from_ts=2000&to_ts=1000")
    assert r.status_code == 422


def test_range_returns_only_in_interval(client, db_session): # Проверка фильтрации по диапазону
    db_session.execute(text(
        "INSERT INTO prices (ticker, price, ts_unix) VALUES "
        "('btc_usd', 90000.0, 1000),"
        "('btc_usd', 91000.0, 2000),"
        "('btc_usd', 92000.0, 3000),"
        "('eth_usd', 3000.0, 2000);"
    ))
    db_session.commit()

    r = client.get("/prices/range?ticker=btc_usd&from_ts=1500&to_ts=3000")
    assert r.status_code == 200

    data = r.json()
    ts_list = [x["ts_unix"] for x in data]
    assert ts_list == [2000, 3000]
    assert all(x["ticker"] == "btc_usd" for x in data)
