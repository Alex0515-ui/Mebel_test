from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum as SQLEnum, Table, Column, ForeignKey, DateTime, func
from enum import Enum
from datetime import datetime

class Category(Enum):
    CHAIR="Chair"
    TABLE="Table"
    SOFA="Sofa"


order_items = Table(
    "order_items",
    Base.metadata,
    Column("order_id", ForeignKey("orders.id")),
    Column("furniture_id", ForeignKey("furnitures.id")),
)

class Furniture(Base):
    __tablename__ = "furnitures"

    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(nullable=False)

    price: Mapped[int] = mapped_column(nullable=False)
    category: Mapped[Category] = mapped_column(SQLEnum(Category), nullable=False, index=True)


class Order(Base):
    __tablename__ = "orders"

    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    user_email : Mapped[str] = mapped_column(nullable=False, index=True)
    total_sum : Mapped[float] = mapped_column(nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    items : Mapped[list[Furniture]] = relationship(secondary=order_items) 


    