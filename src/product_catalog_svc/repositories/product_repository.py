from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from sqlalchemy.orm import selectinload
from typing import List, Optional

from src.product_catalog_svc.db.models import Product
from src.product_catalog_svc.schemas.pydantic_schema import ProductCreate, ProductUpdate


class ProductRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, payload: ProductCreate) -> Product:
        product = Product(**payload.model_dump())
        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)
        return product

    async def get_by_id(self, product_id: str) -> Optional[Product]:
        result = await self.db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .where(Product.id == product_id)
        )
        return result.scalar_one_or_none()

    async def get_by_sku(self, sku: str) -> Optional[Product]:
        result = await self.db.execute(select(Product).where(Product.sku == sku))
        return result.scalar_one_or_none()

    async def get_all(self, skip: int = 0, limit: int = 20) -> List[Product]:
        result = await self.db.execute(
            select(Product)
            .options(selectinload(Product.category))
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()

    async def update(self, product_id: str, payload: ProductUpdate) -> Optional[Product]:
        data = payload.model_dump(exclude_unset=True)
        await self.db.execute(update(Product).where(Product.id == product_id).values(**data))
        await self.db.commit()
        return await self.get_by_id(product_id)

    async def delete(self, product_id: str) -> bool:
        result = await self.db.execute(delete(Product).where(Product.id == product_id))
        await self.db.commit()
        return result.rowcount > 0
