from pydantic import BaseModel, Field

class Category(BaseModel):
    title: str = Field(min_length=2, description="Название категории", example="Продукты")

class ProductCreate(BaseModel):
    name: str = Field(min_length=2, description="Название продукта", example="Молоко")
    category: Category
    price: float = Field(gt=0)
    in_stock: bool = Field(default=True, description="Есть в наличии", example=True)

class UserCreate(BaseModel):
    email: str = Field(description="Email пользователя", example="a@b.com")
    password: str = Field(description='Пароль пользоваталя', example='123456')


    
