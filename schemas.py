from pydantic import BaseModel, field_validator
from models import Category

class CreateItem(BaseModel):
    title: str
    price: int
    category: Category

class CreateOrder(BaseModel):
    items: list[int]


    @field_validator('items')
    def validate_items(cls, items):
        if not items:
            raise ValueError("Список товаров не может быть пустым")
        return items
    

