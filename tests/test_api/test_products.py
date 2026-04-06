import pytest


@pytest.mark.asyncio
async def test_create_product(client):
    payload = {
        "name": "Test Product",
        "description": "A test product",
        "price": 99.99,
        "stock": 10,
        "sku": "TEST-SKU-001",
    }
    response = await client.post("/api/v1/products/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["sku"] == payload["sku"]


@pytest.mark.asyncio
async def test_list_products(client):
    response = await client.get("/api/v1/products/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_get_product_not_found(client):
    response = await client.get("/api/v1/products/nonexistent-id")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_duplicate_sku(client):
    payload = {
        "name": "Dup Product",
        "price": 10.0,
        "stock": 5,
        "sku": "DUP-SKU-001",
    }
    await client.post("/api/v1/products/", json=payload)
    response = await client.post("/api/v1/products/", json=payload)
    assert response.status_code == 409
