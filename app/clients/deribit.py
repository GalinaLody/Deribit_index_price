from decimal import Decimal

import aiohttp

from app.core.exceptions import DeribitError


class DeribitClient:
    """Клиент, работающий с биржей Deribit."""

    def __init__(
        self,
        session: aiohttp.ClientSession,
        base_url: str
    ) -> None:
        self.session = session
        self.base_url = base_url

    async def get_index_price(self, ticker: str) -> Decimal:
        """Получает цену валюты по индексу."""
        url = f'{self.base_url}/public/get_index_price'
        try:
            async with self.session.get(
                url, params={'index_name': ticker},
            ) as response:
                data = await response.json()
        except Exception as error:
            raise DeribitError(f'detail: {error}') from error

        if 'error' in data:
            raise DeribitError(data['error']['message'])
        price = data['result']['index_price']
        return Decimal(str(price))
        

