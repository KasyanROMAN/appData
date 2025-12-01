from __future__ import absolute_import
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')

app = Celery('app', broker='amqp://admin:admin@localhost:5672/', backend='rpc://')

# Автоматически ищет tasks.py в приложениях Django
app.autodiscover_tasks()

# Настройки сериализации
app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)
