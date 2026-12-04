import os
import sys
from src.database import Base, engine

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from src.routers.users import users_router
from src.routers.products import products_router
from src.routers.auth import auth_router
from src.routers.task import task_router
from fastapi.middleware.cors import CORSMiddleware
from src import models 

Base.metadata.create_all(bind=engine)

app = FastAPI( 
    title="Products and Users API",
    description="Тестовая работа с FastAPI, управление продуктами и пользователями",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://pythonfullstackproject-production.up.railway.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],)

app.include_router(auth_router)
app.include_router(task_router)
app.include_router(users_router)
app.include_router(products_router)
