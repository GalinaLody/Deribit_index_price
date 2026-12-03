from typing import AsyncIterator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.requests import Request

from app.services.price_services import PriceService
from app.crud.price import PriceCRUD


async def get_async_session(request: Request) -> AsyncIterator[AsyncSession]:
    """Получение асинхронной сессии для FastAPI Depends."""
    session_maker = request.app.state.session_maker
    async with session_maker() as async_session:
        yield async_session


async def get_price_service(
        session: AsyncSession = Depends(get_async_session)
) -> PriceService:
    return PriceService(PriceCRUD(session))
