from decimal import Decimal
from enum import StrEnum

from sqlalchemy import BigInteger, Enum, Index, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin


class TickerCurrency(StrEnum):
    """Класс описывает варианты тикеров."""

    BTC_USD = 'btc_usd'
    ETH_USD = 'eth_usd'


class Price(CommonMixin, Base):
    """Модель цены валюты."""

    ticker: Mapped[TickerCurrency] = mapped_column(
        Enum(
            TickerCurrency,
            name='ticker_currency',
            values_callable=lambda enum: [i.value for i in enum]
        )
    )
    price: Mapped[Decimal] = mapped_column(Numeric(precision=15, scale=5))
    timestamp: Mapped[int] = mapped_column(BigInteger)

    __table_args__ = (
        Index('idx_prices_ticker_timestamp', 'ticker', 'timestamp'),
    )
