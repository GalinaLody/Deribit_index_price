from contextlib import asynccontextmanager
from typing import AsyncGenerator
from fastapi import FastAPI

from core.settings import get_settings
from core.db import create_engine, create_session_maker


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
