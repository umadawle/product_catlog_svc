from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from src.product_catalog_svc.repositories.category_repository import CategoryRepository
from src.product_catalog_svc.schemas.pydantic_schema import CategoryCreate, CategoryUpdate, CategoryResponse


class CategoryService:

    def __init__(self, db: AsyncSession):
        self.repo = CategoryRepository(db)

    async def create_category(self, payload: CategoryCreate) -> CategoryResponse:
        existing = await self.repo.get_by_name(payload.name)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Category '{payload.name}' already exists."
            )
        category = await self.repo.create(payload)
        return CategoryResponse.model_validate(category)

    async def get_category(self, category_id: str) -> CategoryResponse:
        category = await self.repo.get_by_id(category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found.")
        return CategoryResponse.model_validate(category)

    async def get_all_categories(self, skip: int = 0, limit: int = 20) -> List[CategoryResponse]:
        categories = await self.repo.get_all(skip=skip, limit=limit)
        return [CategoryResponse.model_validate(c) for c in categories]

    async def update_category(self, category_id: str, payload: CategoryUpdate) -> CategoryResponse:
        updated = await self.repo.update(category_id, payload)
        if not updated:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found.")
        return CategoryResponse.model_validate(updated)

    async def delete_category(self, category_id: str) -> dict:
        deleted = await self.repo.delete(category_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found.")
        return {"message": "Category deleted successfully."}
