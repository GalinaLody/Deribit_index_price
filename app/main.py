from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.api.routers import api_v1_router
from app.core.settings import get_settings
from app.core.db import create_engine, create_session_maker
from app.core.exceptions import PriceNotFoundError


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    settings = get_settings()
    async_engine = create_engine(settings.db_url)
    app.state.session_maker = create_session_maker(async_engine)
    yield
    await async_engine.dispose()


app = FastAPI(
    lifespan=lifespan
)


@app.exception_handler(PriceNotFoundError)
async def price_not_found_handler(
    _: Request,
    exception: PriceNotFoundError,
) -> JSONResponse:
    """Превращает PriceNotFoundError в ответ 404."""
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={'detail': str(exception)})


app.include_router(api_v1_router)
