from fastapi import APIRouter, Depends, Query
from typing import List

from src.product_catalog_svc.schemas.pydantic_schema import ProductCreate, ProductUpdate, ProductResponse, MessageResponse
from src.product_catalog_svc.services.product_service import ProductService
from src.product_catalog_svc.router.dependencies import get_product_service

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("/", response_model=ProductResponse, status_code=201)
async def create_product(
    payload: ProductCreate,
    service: ProductService = Depends(get_product_service)
):
    return await service.create_product(payload)


@router.get("/", response_model=List[ProductResponse])
async def list_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    service: ProductService = Depends(get_product_service)
):
    return await service.get_all_products(skip=skip, limit=limit)


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: str,
    service: ProductService = Depends(get_product_service)
):
    return await service.get_product(product_id)


@router.patch("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: str,
    payload: ProductUpdate,
    service: ProductService = Depends(get_product_service)
):
    return await service.update_product(product_id, payload)


@router.delete("/{product_id}", response_model=MessageResponse)
async def delete_product(
    product_id: str,
    service: ProductService = Depends(get_product_service)
):
    return await service.delete_product(product_id)
