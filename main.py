from fastapi import FastAPI, HTTPException
from database import Base, engine, db_dependency
from models import Furniture, Order, Category
from schemas import CreateOrder, CreateItem
from email_service import send_order_email
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s | %(name)s | %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI()


Base.metadata.create_all(bind=engine)

@app.get("/furnitures")
def get_furnitures(db: db_dependency, category: Category = None, offset: int = 0, limit: int = 10,):
    all_furnitures = db.query(Furniture)
    if category:
        all_furnitures.filter(Furniture.category == category)

    return all_furnitures.order_by(Furniture.title.asc()).offset(offset).limit(limit).all()


@app.get("/furnitures/{id}")
def get_furniture(id: int, db: db_dependency):
    furniture = db.query(Furniture).filter(Furniture.id == id).first()
    if not furniture:
        raise HTTPException(status_code=404, detail= 'Данная мебель не найдена')
    
    return furniture

@app.post("/furniture")
def create_furniture(data: CreateItem, db: db_dependency):
    item = Furniture(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)

    logger.info("Мебель создана!")

    return item

@app.post("/orders")
def create_order(email: str, db: db_dependency, order_data: CreateOrder):
    product_prices = 0
    items = []
    for id in order_data.items:

        furniture = db.query(Furniture).filter(Furniture.id == id).first()
        if not furniture:
            raise HTTPException(status_code=404, detail='Товар не найден')
        
        items.append(furniture)
        product_prices += furniture.price

    order = Order(user_email=email, total_sum=product_prices, items=items)

    db.add(order)
    db.commit()
    db.refresh(order)

    send_order_email(user_email=email, items=[i.title for i in items], total=product_prices)

    logger.info("Заказ успешно создан")
    return order


@app.get("/orders")
def get_my_orders(email: str, db: db_dependency, offset: int = 0, limit: int = 10):
    orders = db.query(Order).filter(Order.user_email == email)
    return orders.order_by(Order.created_at.asc()).offset(offset).limit(limit).all()



