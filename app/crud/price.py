from collections.abc import Sequence
from decimal import Decimal

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.price import Price


class PriceCRUD:
    """CRUD-операции с моделью Price."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    def get_all_prices(
            self,
            ticker: str
    ) -> Select[Price]:
        """Возвращает запрос записей указанной валюты (без выполнения)."""
        return select(Price).where(Price.ticker == ticker)

    async def create(
            self,
            ticker: str,
            price: Decimal,
            timestamp: int,
    ) -> Price:
        """Создает объект модели Price."""

        db_obj = Price(
            ticker=ticker,
            price=price,
            timestamp=timestamp
        )
        self.session.add(db_obj)
        await self.session.commit()
        await self.session.refresh(db_obj)
        return db_obj

    async def get_all_prices_ticker(
            self,
            ticker: str,
    ) -> Sequence[Price]:
        """Возвращает все данные по указанной валюте."""
        all_prices = self.get_all_prices(
            ticker
        ).order_by(Price.timestamp.asc())
        result = await self.session.execute(all_prices)
        return result.scalars().all()

    async def get_last_price_ticker(
            self,
            ticker: str,
    ) -> Price | None:
        """Возвращает последнюю цену указанной валюты"""
        all_prices = self.get_all_prices(
            ticker
        ).order_by(Price.timestamp.desc())
        result = await self.session.execute(all_prices)
        return result.scalars().first()

    async def get_prices_ticker_by_period(
            self,
            ticker: str,
            timestamp_from: int,
            timestamp_to: int,
    ) -> Sequence[Price]:
        """Возвращаяет цены указанной валюты в заданную дату."""
        all_prices = await self.session.execute(
            select(Price).where(
                Price.ticker == ticker,
                timestamp_from <= Price.timestamp,
                Price.timestamp <= timestamp_to
            ).order_by(Price.timestamp.asc())
        )
        return all_prices.scalars().all()
