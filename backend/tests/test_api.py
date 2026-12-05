
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_products(client):
    response = client.get("/api/v1/products")

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_create_order(client):
    response = client.post(
        "/api/v1/orders",
        json={
            "product_id": 1,
            "quantity": 1
        }
    )

    assert response.status_code == 200
    assert response.json()["quantity"] == 1
    assert response.json()["total_price"] == 55000


def test_invalid_order(client):
    response = client.post(
        "/api/v1/orders",
        json={
            "product_id": 1,
            "quantity": -5
        }
    )

    assert response.status_code == 422

def test_search_products(client):
    response = client.get(
        "/api/v1/products/search?name=phone"
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1
