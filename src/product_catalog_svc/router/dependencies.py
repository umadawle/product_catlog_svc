from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.product_catalog_svc.db.session import get_db
from src.product_catalog_svc.services.product_service import ProductService
from src.product_catalog_svc.services.category_service import CategoryService


async def get_product_service(db: AsyncSession = Depends(get_db)) -> ProductService:
    return ProductService(db)


async def get_category_service(db: AsyncSession = Depends(get_db)) -> CategoryService:
    return CategoryService(db)
