from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from src.product_catalog_svc.repositories.product_repository import ProductRepository
from src.product_catalog_svc.schemas.pydantic_schema import ProductCreate, ProductUpdate, ProductResponse


class ProductService:

    def __init__(self, db: AsyncSession):
        self.repo = ProductRepository(db)

    async def create_product(self, payload: ProductCreate) -> ProductResponse:
        existing = await self.repo.get_by_sku(payload.sku)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Product with SKU '{payload.sku}' already exists."
            )
        product = await self.repo.create(payload)
        return ProductResponse.model_validate(product)

    async def get_product(self, product_id: str) -> ProductResponse:
        product = await self.repo.get_by_id(product_id)
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
        return ProductResponse.model_validate(product)

    async def get_all_products(self, skip: int = 0, limit: int = 20) -> List[ProductResponse]:
        products = await self.repo.get_all(skip=skip, limit=limit)
        return [ProductResponse.model_validate(p) for p in products]

    async def update_product(self, product_id: str, payload: ProductUpdate) -> ProductResponse:
        updated = await self.repo.update(product_id, payload)
        if not updated:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
        return ProductResponse.model_validate(updated)

    async def delete_product(self, product_id: str) -> dict:
        deleted = await self.repo.delete(product_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
        return {"message": "Product deleted successfully."}
