import asyncio

import aiohttp

from app.clients.deribit import DeribitClient
from app.core.settings import get_settings
from app.core.db import create_engine, create_session_maker
from app.crud.price import PriceCRUD
from app.proj_celery.celery_app import celery_app
from app.services.price_collector import PriceCollector


async def _collect_price() -> None:
    """Собирает информацию о ценах валют и записывает в базу данных."""
    settings = get_settings()
    engine = create_engine(settings.db_url)
    session_maker = create_session_maker(engine)
    try:
        async with aiohttp.ClientSession() as deribit_session:
            async with session_maker() as db_session:
                client = DeribitClient(
                    deribit_session,
                    settings.deribit_base_url
                )
                crud_price = PriceCRUD(db_session)
                collector = PriceCollector(client, crud_price)
                await collector.collect(settings.ticker_currency_list)
    finally:
        await engine.dispose()


@celery_app.task(
    name='app.proj_celery.tasks.collect_price'
)
def collect_price() -> None:
    """Задача Celary: раз в минуту собирает цену валюты и записывает в базу."""
    asyncio.run(_collect_price())
