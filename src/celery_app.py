import os
from celery import Celery

broker = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
backend = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")

celery_app = Celery("tasks", broker=broker, backend=backend)

@celery_app.task
def send_welcome_email(email: str):
    import time
    time.sleep(15)
    print(f"Письмо отправлено на {email}")
    return {"status": "sent", "email": email}