from Celery.celery import celery_worker
from Helper.whatsapp import send_message


@celery_worker.task(bind=True, max_retries=200)
def send_whatsapp_message(self, user_id, mobile, message, file, file_type):

    try:
        response = send_message(user_id, mobile, message, file, file_type)

        if response["status_code"] != 200:
            self.retry(countdown=2 * 60 * 60)  # 2 hour

    except Exception:
        self.retry(countdown=2 * 60 * 60)  # 2 hour
