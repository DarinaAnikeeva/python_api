from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import select
from slowapi import Limiter
from slowapi.util import get_remote_address
from src.database import get_session
from src.models import User
from src.schemas import UserCreate
from src.security import create_access_token, hash_password, verify_password
from src.celery_app import send_welcome_email

auth_router = APIRouter(prefix='/auth', tags=['Авторизация'])

limiter = Limiter(key_func=get_remote_address)

@auth_router.post("/register")
def register(data: UserCreate, session: Session = Depends(get_session)):
    existing = session.execute(
        select(User).where(User.email == data.email)
    ).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=409, detail="Email уже зарегистрирован")

    user = User(email=data.email, hashed_password=hash_password(data.password))
    session.add(user)
    session.commit()

    task = send_welcome_email.delay(user.email)

    return {
        "id": user.id,
        "email": user.email,
        "task_id": task.id,  
    }



@auth_router.post("/login")
@limiter.limit("5/minute")
def login(
    request: Request, 
    form_data: OAuth2PasswordRequestForm = Depends(), 
    session: Session = Depends(get_session)):
    user = session.execute(
        select(User).where(User.email == form_data.username)
    ).scalar_one_or_none()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Неверный email или пароль")

    return {"access_token": create_access_token(user.id), "token_type": "bearer"}