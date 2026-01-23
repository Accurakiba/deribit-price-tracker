import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.deps import get_db
from app.db.session import SessionLocal
from app.models.price import Price


@pytest.fixture(scope="session")
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture(scope="function")
def db_session():
    db = SessionLocal()
    try:
        db.query(Price).delete()
        db.commit()
        yield db
    finally:
        db.close()


@pytest.fixture(scope="function", autouse=True)
def override_get_db(db_session):
    def _get_db_override():
        yield db_session

    app.dependency_overrides[get_db] = _get_db_override
    yield
    app.dependency_overrides.clear()
