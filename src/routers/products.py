from fastapi import APIRouter, Depends, HTTPException
from src.models import User, UserRole
from src.role import require_role 
from src.schemas import ProductCreate

products_router = APIRouter(prefix="/products", tags=["Продукты"])

products = {1: {"name": "Молоко"}, 2: {"name": "Яблоко"}}

@products_router.post('', summary="Создание продукта", description="Создает новый продукт и возвращает его данные")
def product_create(product: ProductCreate):
    new_id = max(products.keys(), default=0) + 1
    products[new_id] = product.model_dump()
    return products[new_id]

@products_router.get('', summary="Список продуктов", description="Возвращает список продуктов с указанным лимитом и смещением")
def list_products(limit: int = 10, offset: int = 0):
    return {'limit': limit, 'offset': offset, 'data': list(products.values())[offset:offset + limit]}

@products_router.get('/{product_id}', 
        summary="Получить товар по id",
        description="Возвращает информацию о товаре по его идентификатору. "
                    "Если товар не найден, возвращает ошибку 404.",
)
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Товар не найден")
    return {'product_id': product_id, **products[product_id]}

@products_router.delete("/products/{product_id}")
def delete_product(
    product_id: int,
    current_user: User = Depends(require_role(UserRole.ADMIN)),
):
    products.pop(product_id, None)
    return {"status": "удалено"}