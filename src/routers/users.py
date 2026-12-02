from fastapi import APIRouter, Depends, HTTPException
from src.models import User, UserRole
from src.role import require_role
from src.schemas import UserCreate
from src.security import get_current_user

users_router = APIRouter(prefix="/users", tags=["Пользователи"])
users = {1: {"email": "Анна", 'password': '123456'}, 2: {"name": "Иван"}}

@users_router.get("/profile")
def read_profile(current_user: User = Depends(get_current_user)):
    return {"id": current_user.id, "email": current_user.email}

@users_router.get("", summary="Список пользователей")
def list_users(limit: int = 10, offset: int = 0):
    return {"limit": limit, "offset": offset, "data": list(users.values())[offset:offset + limit]}

@users_router.post('', summary="Создание пользователя")
def user_create(user: UserCreate):

    return {'email': user.email}

@users_router.get('/{user_id}/orders', summary="Список заказов пользователя")
def get_user_orders(user_id: int, status: str | None = None):
    if status:
        return {'user_id': user_id, 'filter': status}
    return {'user_id': user_id, 'filter': 'все заказы'}

@users_router.get("/{user_id}", summary="Получить пользователя по id")
def get_user(user_id: int):
    return users.get(user_id, {"error": "не найден"})

@users_router.post("", 
          summary="Создание пользователя", 
          description="Создает нового пользователя, если email уникален, если нет, то возвращает ошибку 409")
def create_user(user: UserCreate):
    for existing_user in users.values():
        if existing_user["email"] == user.email:
            raise HTTPException(
                status_code=409,
                detail="Пользователь с таким email уже существует"
            )
    new_id = len(users) + 1
    users[new_id] = user.model_dump()
    return users[new_id]

@users_router.delete("/{user_id}", summary="Удаление пользователя")
def delete_user(user_id: int, current_user: User = Depends(require_role(UserRole.ADMIN))):
    users.pop(user_id, None)
    return {"status": "удалено"}

