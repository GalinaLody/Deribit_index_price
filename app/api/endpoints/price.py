from collections.abc import Sequence

from fastapi import APIRouter, Depends, Query
from typing import Annotated

from app.api.dependencies import get_price_service
from app.models.price import TickerCurrency, Price
from app.shemas.price import PriceInfo
from app.services.price_services import PriceService
from app.api.validators import ValidatorDateDep


router = APIRouter()


@router.get(
    '',
    response_model=list[PriceInfo],
    summary='Получение списка цен валюты',
)
async def get_all_prices(
    ticker: TickerCurrency,
    service: PriceService = Depends(get_price_service)
) -> Sequence[Price]:
    """Получение списка цен заданной валюты.

    Возвращает список цен указанной валюты или сообщает,
    что цены не найдены.
    """
    return await service.get_all_prices_ticker_or_raise(ticker)


@router.get(
    '/latest',
    response_model=PriceInfo,
    summary='Получение последней цены валюты',
)
async def get_latest_price(
    ticker: TickerCurrency,
    service: PriceService = Depends(get_price_service)
) -> Price:
    """Получение последней цены заданной валюты.

    Возвращает последнюю цену указанной валюты или сообщает,
    что цены не найдены.
    """
    return await service.get_last_price_ticker_or_raise(ticker)


@router.get(
    '/by_date',
    response_model=list[PriceInfo],
    summary='Получение списка цен валюты в заданную дату',
)
async def get_prices_by_date(
    ticker: TickerCurrency,
    day: Annotated[
        ValidatorDateDep,
        Query(
            description='Дата в формате ДД.MM.ГГГГ',
            examples=['03.12.2026']
        ),
    ],
    service: PriceService = Depends(get_price_service)
) -> Sequence[Price]:
    """Получение списка цен заданной валюты в указанную дату."""

    return await service.converted_date_get_prices_or_raise(
        ticker, day
    )
