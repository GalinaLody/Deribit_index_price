from decimal import Decimal

from pydantic import ConfigDict, BaseModel, PositiveInt

from app.models.price import TickerCurrency


class PriceInfo(BaseModel):
    """Класс схемы, описывающий полные данные о текущей цене валюты."""

    id: int
    ticker: TickerCurrency
    price: Decimal
    timestamp: PositiveInt

    model_config = ConfigDict(from_attributes=True)