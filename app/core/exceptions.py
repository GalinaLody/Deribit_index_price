class DeribitError(Exception):
    """Не удалось получить данные от биржи Deribit."""


class PriceCollectorError(Exception):
    """Ошибка сборщика цены валюты."""