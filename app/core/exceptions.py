class DeribitError(Exception):
    """Не удалось получить данные от биржи Deribit."""


class PriceCollectorError(Exception):
    """Ошибка сборщика цены валюты."""


class PriceNotFoundError(Exception):
    """Список цен по валюте не найде."""
