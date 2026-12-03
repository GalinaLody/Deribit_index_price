from collections.abc import Sequence
from datetime import date, datetime, time, timezone, timedelta

from app.crud.price import PriceCRUD
from app.models.price import Price
from app.core.exceptions import PriceNotFoundError


class PriceService:

    def __init__(self, crud: PriceCRUD) -> None:
        self.crud = crud

    async def get_all_prices_ticker_or_raise(
            self,
            ticker: str
    ) -> Sequence[Price]:
        """Возвращает список цен указанной валюты или сообщает,
        что цены не найдены.
        """
        prices = await self.crud.get_all_prices_ticker(
            ticker
        )
        if not prices:
            raise PriceNotFoundError(f'Цены по валюте {ticker} не найдены.')
        return prices

    async def get_last_price_ticker_or_raise(
            self,
            ticker: str
    ) -> Price:
        """Возвращает последнюю цену указанной валюты или сообщает,
        что цены не найдены.
        """
        price = await self.crud.get_last_price_ticker(ticker)
        if price is None:
            raise PriceNotFoundError(f'Цены по валюте {ticker} не найдены.')
        return price

    async def converted_date_get_prices_or_raise(
            self,
            ticker: str,
            day: date
    ) -> Sequence[Price]:
        """Конвертирует дату в формат в UNIX,
        возвращает список цен валюты в указанную дату
        или сообщает, что цен не найдено.
        """
        start_day = datetime.combine(day, time.min, tzinfo=timezone.utc)
        end_day = start_day + timedelta(days=1)
        timestamp_from = int(start_day.timestamp())
        timestamp_to = int(end_day.timestamp())
        prices = await self.crud.get_prices_ticker_by_period(
            ticker,
            timestamp_from,
            timestamp_to
        )
        if not prices:
            raise PriceNotFoundError(
                f'Цены по валюте {ticker} за {day} не найдены.'
            )
        return prices
