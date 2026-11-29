from sqlalchemy import Column, String, Integer, Date, ForeignKey

from src.database.connection import Base


class Order(Base):

    __tablename__ = "orders"

    order_id = Column(
        String,
        primary_key=True
    )

    status = Column(
        String,
        nullable=False
    )


class Product(Base):

    __tablename__ = "products"

    product_name = Column(
        String,
        primary_key=True
    )

    quantity = Column(
        Integer,
        nullable=False
    )


class Delivery(Base):

    __tablename__ = "deliveries"

    order_id = Column(
        String,
        ForeignKey("orders.order_id"),
        primary_key=True
    )

    delivery_date = Column(
        Date,
        nullable=False
    )
