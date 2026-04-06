from fastapi import APIRouter, Depends, Query
from typing import List

from src.product_catalog_svc.schemas.pydantic_schema import CategoryCreate, CategoryUpdate, CategoryResponse, MessageResponse
from src.product_catalog_svc.services.category_service import CategoryService
from src.product_catalog_svc.router.dependencies import get_category_service

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.post("/", response_model=CategoryResponse, status_code=201)
async def create_category(
    payload: CategoryCreate,
    service: CategoryService = Depends(get_category_service)
):
    return await service.create_category(payload)


@router.get("/", response_model=List[CategoryResponse])
async def list_categories(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    service: CategoryService = Depends(get_category_service)
):
    return await service.get_all_categories(skip=skip, limit=limit)


@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(
    category_id: str,
    service: CategoryService = Depends(get_category_service)
):
    return await service.get_category(category_id)


@router.patch("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: str,
    payload: CategoryUpdate,
    service: CategoryService = Depends(get_category_service)
):
    return await service.update_category(category_id, payload)


@router.delete("/{category_id}", response_model=MessageResponse)
async def delete_category(
    category_id: str,
    service: CategoryService = Depends(get_category_service)
):
    return await service.delete_category(category_id)
