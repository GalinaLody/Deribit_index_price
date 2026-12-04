from datetime import datetime, timezone

from app.clients.deribit import DeribitClient
from app.core.exceptions import PriceCollectorError
from app.crud.price import PriceCRUD


class PriceCollector:
    """Получает цену с биржи и сохраняет в базу данных."""

    def __init__(
            self,
            client: DeribitClient,
            crud: PriceCRUD
    ) -> None:
        self.client = client
        self.crud = crud

    async def collect(self, tickers: list[str]) -> None:
        """Получает цену тикера и сохраняет в базу ticker,
        price и timestamp.
        """
        timestamp = int(datetime.now(timezone.utc).timestamp())
        for ticker in tickers:
            try:
                price = await self.client.get_index_price(ticker)
                await self.crud.create(ticker, price, timestamp)
            except Exception as error:
                raise PriceCollectorError(
                    f'Не удалось собрать цену {ticker}: {error}'
                ) from error
