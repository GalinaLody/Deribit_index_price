from functools import lru_cache
from urllib.parse import quote

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения."""

    # Настройки подключения к БД
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_server: str = 'localhost'
    postgres_port: int = 5432

    # Настройки RabbitMQ и Celery
    rabbitmq_user: str
    rabbitmq_password: SecretStr
    rabbitmq_server: str = 'localhost'
    rabbitmq_port: int = Field(default=5672, ge=1, le=65535)
    rabbitmq_vhost: str = '/'
    #celery_task_default_queue: str = Field(default='collect prices', min_length=1)
    #celery_broker_heartbeat: int = Field(default=30, gt=0)

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore',
        env_ignore_empty=True
    )

    @property
    def db_url(self) -> str:
        """Строка подключения к БД."""
        return (
            f'postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}@'
            f'{self.postgres_server}:{self.postgres_port}/{self.postgres_db}'
        )

    @property
    def celery_broker_url(self) -> str:
        """Строка подключения Celery к RabbitMQ."""
        user = quote(self.rabbitmq_user, safe='')
        password = quote(self.rabbitmq_password.get_secret_value(), safe='')
        vhost = quote(self.rabbitmq_vhost, safe='')
        return f'amqp://{user}:{password}@{self.rabbitmq_server}:{self.rabbitmq_port}/{vhost}'


@lru_cache
def get_settings() -> Settings:
    return Settings()

