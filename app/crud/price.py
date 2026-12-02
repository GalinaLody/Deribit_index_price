from collections.abc import Sequence
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.price import Price


class PriceCRUD:
    """CRUD-операции с моделью Price."""
    
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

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
        all_prices = await self.session.execute(
            select(Price).where(
                Price.ticker == ticker
            ).order_by(Price.timestamp.asc())
        )
        return all_prices.scalars().all()

    async def get_latest_price_ticker(
            self,
            ticker: str,
    ) -> Price | None:
        """Возвращает последнюю цену указанной валюты"""
        order_prices = await self.session.execute(
            select(Price).where(
                Price.ticker == ticker,
            ).order_by(Price.timestamp.desc())
        )
        return order_prices.scalars().first()

    async def get_prices_ticker_by_period(
            self,
            ticker: str,
            timestamp_from: int,
            timestamp_to: int,
    ) -> Sequence[Price]:
        """Возвращаяет цены указанной валюты в заданную дату."""
        prices_ticker = await self.session.execute(
            select(Price).where(
                Price.ticker == ticker,
                timestamp_from <= Price.timestamp,
                Price.timestamp <= timestamp_to
            ).order_by(Price.timestamp.asc())
        )
        return prices_ticker.scalars().all()
