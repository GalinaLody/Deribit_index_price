from typing import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession
from starlette.requests import Request


async def get_async_session(request: Request) -> AsyncIterator[AsyncSession]:
    """"Получение асинхронной сессии для FastAPI Depends."""
    session_maker = request.app.state.session_maker
    async with session_maker() as async_session:
        yield async_session
