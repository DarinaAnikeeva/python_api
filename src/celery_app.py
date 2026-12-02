from celery import Celery

celery_app = Celery(
    "tasks",
    broker="redis://localhost:6379/0",   
    backend="redis://localhost:6379/1", 
)

@celery_app.task
def send_welcome_email(email: str):
    import time
    time.sleep(15)
    print(f"Письмо отправлено на {email}")
    return {"status": "sent", "email": email}