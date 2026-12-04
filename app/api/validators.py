from datetime import date, datetime
from typing import Annotated

from pydantic import BeforeValidator


def normalize_date(value: str):
    """Переводит строку ДД.ММ.ГГГГ в дату."""
    if isinstance(value, str):
        try:
            return datetime.strptime(value, '%d.%m.%Y').date()
        except ValueError as exc:
            raise ValueError(
                'Некорректный формат даты. Используйте ДД.MM.ГГГГ'
            ) from exc
    return value


ValidatorDateDep = Annotated[date, BeforeValidator(normalize_date)]
