from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from typing import List, Optional

from src.product_catalog_svc.db.models import Category
from src.product_catalog_svc.schemas.pydantic_schema import CategoryCreate, CategoryUpdate


class CategoryRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, payload: CategoryCreate) -> Category:
        category = Category(**payload.model_dump())
        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)
        return category

    async def get_by_id(self, category_id: str) -> Optional[Category]:
        result = await self.db.execute(select(Category).where(Category.id == category_id))
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Optional[Category]:
        result = await self.db.execute(select(Category).where(Category.name == name))
        return result.scalar_one_or_none()

    async def get_all(self, skip: int = 0, limit: int = 20) -> List[Category]:
        result = await self.db.execute(select(Category).offset(skip).limit(limit))
        return result.scalars().all()

    async def update(self, category_id: str, payload: CategoryUpdate) -> Optional[Category]:
        data = payload.model_dump(exclude_unset=True)
        await self.db.execute(update(Category).where(Category.id == category_id).values(**data))
        await self.db.commit()
        return await self.get_by_id(category_id)

    async def delete(self, category_id: str) -> bool:
        result = await self.db.execute(delete(Category).where(Category.id == category_id))
        await self.db.commit()
        return result.rowcount > 0
