from fastapi import APIRouter
from src.celery_app import celery_app
from celery.result import AsyncResult

task_router = APIRouter(prefix="/task", tags=["Задачи celery"])

@task_router.get("/{task_id}")
def get_task_status(task_id: str):
    task = AsyncResult(task_id, app=celery_app)

    if task.state == "PENDING":
        return {
            "task_id": task_id,
            "status": "pending",
            "result": None,
            "info": "Задача ещё не началась",
        }
    elif task.state == "STARTED":
        return {
            "task_id": task_id,
            "status": "started",
            "result": None,
            "info": "Задача выполняется",
        }
    elif task.state == "SUCCESS":
        return {
            "task_id": task_id,
            "status": "success",
            "result": task.result, 
        }
    elif task.state == "FAILURE":
        return {
            "task_id": task_id,
            "status": "failure",
            "result": str(task.result),
        }
    else:
        return {"task_id": task_id, "status": task.state}