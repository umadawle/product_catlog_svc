# Product Catalog Service

A FastAPI microservice for managing products and categories.

## Project Structure

```
product_catalog_svc/
├── src/
│   └── product_catalog_svc/
│       ├── core/
│       │   ├── config.py        # App settings (pydantic-settings)
│       │   └── security.py      # JWT token helpers
│       ├── db/
│       │   ├── models.py        # SQLAlchemy ORM models
│       │   └── session.py       # Async DB engine & session
│       ├── repositories/
│       │   ├── product_repository.py
│       │   └── category_repository.py
│       ├── router/
│       │   ├── dependencies.py  # FastAPI dependency injection
│       │   ├── product.py       # Product endpoints
│       │   └── category.py      # Category endpoints
│       ├── schemas/
│       │   └── pydantic_schema.py  # All request/response schemas
│       ├── services/
│       │   ├── product_service.py
│       │   └── category_service.py
│       ├── __init__.py
│       └── main.py
├── tests/
│   ├── test_api/
│   │   ├── test_products.py
│   │   └── test_categories.py
│   └── conftest.py
├── .env.docker
├── .env.local
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## Getting Started

```bash
# Install dependencies
poetry install

# Run locally with Poetry
poetry run uvicorn src.product_catalog_svc.main:app --reload

# Run tests
poetry run pytest --cov=src tests/

# Run with Docker
docker-compose up --build
```

## API Endpoints

| Method | Endpoint                        | Description         |
|--------|---------------------------------|---------------------|
| POST   | /api/v1/products/               | Create product      |
| GET    | /api/v1/products/               | List products       |
| GET    | /api/v1/products/{id}           | Get product         |
| PATCH  | /api/v1/products/{id}           | Update product      |
| DELETE | /api/v1/products/{id}           | Delete product      |
| POST   | /api/v1/categories/             | Create category     |
| GET    | /api/v1/categories/             | List categories     |
| GET    | /api/v1/categories/{id}         | Get category        |
| PATCH  | /api/v1/categories/{id}         | Update category     |
| DELETE | /api/v1/categories/{id}         | Delete category     |
| GET    | /health                         | Health check        |
