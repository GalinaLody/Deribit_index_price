# Deribit Index Price

Сервис раз в минуту получает с криптобиржи Deribit индексную цену btc_usd и eth_usd и сохраняет в PostgreSQL тикер, цену и время в UNIX timestamp. Сохранённые данные отдаёт внешнее API на FastAPI.


# Стек проекта
- Python 3.12
- FastAPI
- Pydanti
- PostgreSQL
- SQLAlchemy
- Alembic
- Celery
- RabbitMQ
- Docker 
- Docker Compose

## Начало работы с проектом.

Необходимо клонировать репозиторий и перейти в него в командной строке:
```
git clone git@github.com:GalinaLody/Deribit_index_price.git

cd Deribit_index_price
```

Cоздать переменные окружения .env на основании .env.example:
```
cp .env.example .env
```

## Запустить проект локально в контейнерах.

Собрать образ и запустить контейнеры:
```
docker compose up -d --build
```

Выполнить миграции:
```
docker compose run --rm app alembic upgrade head
```

Для остановки:
```
docker compose down
```

## Запустить проект локально без контейнеров.

PostgreSQL и RabbitMQ при этом всё равно запускаются в Docker.

В .env поменять хосты на localhost:
```
POSTGRES_SERVER=localhost
RABBITMQ_SERVER=localhost
```

Создать виртуальное окружение и установить зависимости:
```
python -m venv venv
source venv/bin/activate        # Windows (Git Bash):source venv/Scripts/activate
pip install -r requirements.txt
```

Запустить БД и RabbitMQ, применить миграции:
```
docker compose up -d db rabbitmq
alembic upgrade head
```

Запустить API, worker и beat — каждый в отдельном терминале:
```
uvicorn app.main:app --reload
celery -A app.proj_celery.celery_app:celery_app worker --loglevel=info
celery -A app.proj_celery.celery_app:celery_app beat --loglevel=info
```

На Windows Celery worker не поддерживает режим по умолчанию, поэтому worker запускается с флагом --pool=solo:
```
celery -A app.proj_celery.celery_app:celery_app worker --loglevel=info --pool=solo
```

## После запуска доступны:

- [API](http://localhost:8000) 
- [API-документацияи](http://localhost:8000/docs)
- интерфейс [RabbitMQ] (http://localhost:15672)

## API

API принимает только GET-запросы на следующие эндпоинты:
- http://localhost:8000/api/v1/prices
- http://localhost:8000/api/v1/prices/latest
- http://localhost:8000/api/v1/prices/by_date
У каждого запроса должен быть обязательный query-параметр ticker. Допустимые значения: btc_usd, eth_usd.

## Design decisions

Три уровня кода: точки входа, сервисы, клиент и CRUD
* Контекст: данные приходят из двух мест (задача Celery и HTTP-запросы к API), и логика не должна дублироваться или зависеть от того, откуда её вызвали.
* Решение: точки входа (задача Celery collect_price и эндпоинты FastAPI) вызывают только сервисы. Сервисы вызывают DeribitClient и PriceCRUD. Клиент и CRUD ничего не знают друг о друге и о том, кто их вызывает. Готовые объекты передаются в конструктор, а собираются в двух местах: в tasks.py для Celery и в dependencies.py для API.

Брокер RabbitMQ
* Контекст: Celery нужен брокер, через который beat передаёт задачи worker.
* Решение: RabbitMQ — основной брокер в документации Celery. Подключение — под отдельным пользователем из .env. Отказалась от пользователя guest: он подключается только с localhost, и из другого контейнера его не пустят.

Настройки без глобальных переменных
* Контекст: критерий ТЗ — отсутствие глобальных переменных.
* Решение: все настройки собраны в классе Settings. Объект настроек не создаётся при импорте: его возвращает функция get_settings() с lru_cache. Engine и фабрика сессий API создаются в lifespan при запуске приложения и хранятся в app.state. Настройки читаются один раз, при первом вызове. На уровне модулей остались только объекты фреймворков: app FastAPI, celery_app и роутеры.

## Автор.

[Галина Лодыгина](Zolotova.G.A@yandex.ru)