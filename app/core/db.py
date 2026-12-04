from sqlalchemy import MetaData, Integer
from sqlalchemy.ext.asyncio import (
    AsyncEngine, AsyncSession,
    create_async_engine, async_sessionmaker
)
from sqlalchemy.orm import (
    DeclarativeBase, declared_attr, Mapped, mapped_column
)


def create_engine(db_url: str) -> AsyncEngine:
    """Создает асинхронный движок."""
    return create_async_engine(
        url=db_url,
        pool_pre_ping=True
    )


def create_session_maker(
        async_engine: AsyncEngine
) -> async_sessionmaker[AsyncSession]:
    """Создает фабрику сессий."""
    return async_sessionmaker(
        async_engine,
        expire_on_commit=False
    )


class Base(DeclarativeBase):
    """Базовый класс модели.

    Устанавливает шаблон имени индексов и ограничени.
    Для ограничения: имя таблицы + свое имя ограничения.
    Для индекса: имя таблицы + имя первой колонки индекса.
    """
    convention = {
        'ck': 'ck_%(table_name)s_%(constraint_name)s',
        'ix': 'ix_%(column_0_label)s'
    }
    metadata = MetaData(naming_convention=convention)


class CommonMixin:
    """Класс-миксин для моделей.

    Имя таблиц создается из названия моделей
    в нижнем регистре и окончанием s.
    Добавляет в модель первичный ключ ID.

    """

    @declared_attr
    def __tablename__(cls):
        return f'{cls.__name__.lower()}s'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
