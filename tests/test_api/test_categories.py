import pytest


@pytest.mark.asyncio
async def test_create_category(client):
    payload = {"name": "Electronics", "description": "Electronic products"}
    response = await client.post("/api/v1/categories/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == payload["name"]


@pytest.mark.asyncio
async def test_list_categories(client):
    response = await client.get("/api/v1/categories/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_get_category_not_found(client):
    response = await client.get("/api/v1/categories/nonexistent-id")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_duplicate_category(client):
    payload = {"name": "UniqueCategory"}
    await client.post("/api/v1/categories/", json=payload)
    response = await client.post("/api/v1/categories/", json=payload)
    assert response.status_code == 409
