import os
from celery import Celery
from Helper.env import envVars


celery_worker = Celery(
    __name__,
    broker=f"amqp://{envVars.RABBITMQ_DEFAULT_USER}:{envVars.RABBITMQ_DEFAULT_PASS}@{envVars.RABBITMQ_DEFAULT_VHOST}:{envVars.RABBITMQ_DEFAULT_PORT}//",
    backend="rpc://",
)

celery_worker.conf.update(
    imports=["Celery.tasks"],
    broker_connection_retry_on_startup=True,
    task_track_started=True,
)
