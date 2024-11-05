from Celery.celery import celery_worker
from Helper.whatsapp import send_message
import random


@celery_worker.task(bind=True, max_retries=200)
def send_whatsapp_message(self, user_id, mobile, message, file, file_type):
    retry_time = random.randint(2 * 60 * 60, 4 * 60 * 60)

    try:
        response = send_message(user_id, mobile, message, file, file_type)

        if response["status_code"] != 200:
            raise self.retry(exc=response["message"], countdown=retry_time)

    except Exception as exc:
        raise self.retry(exc=exc, countdown=retry_time)
