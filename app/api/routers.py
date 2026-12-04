from fastapi import APIRouter

from app.api import price_router

api_v1_router = APIRouter(prefix='/api/v1')

api_v1_router.include_router(
    price_router,
    prefix='/prices',
    tags=['Цены валют']
)
