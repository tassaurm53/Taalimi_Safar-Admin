import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taalimi_safar_backend.settings')
app = Celery('taalimi_safar_backend')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()