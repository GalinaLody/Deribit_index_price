from celery import Celery

from app.core.settings import get_settings

celery_app = Celery(
    'proj_celery',
    broker=get_settings().celery_broker_url,
    include=['app.proj_celery.tasks']
)

celery_app.conf.update(
    timezone='UTC',
    broker_connection_retry_on_startup=True,
    beat_schedule={
        'collect_price_every_minute': {
            'task': 'app.proj_celery.tasks.collect_price',
            'schedule': 60.0,
            'options': {'expires': 55},
        }
    }
)
