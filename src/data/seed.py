from datetime import date

from src.database.connection import engine, Base, SessionLocal
from src.database.models import Order, Product, Delivery


Base.metadata.create_all(bind=engine)


def seed_data():

    with SessionLocal() as db:

        db.merge(Order(order_id="ORD101", status="Shipped"))
        db.merge(Order(order_id="ORD102", status="Delivered"))
        db.merge(Order(order_id="ORD103", status="Processing"))

        db.merge(Product(product_name="iphone", quantity=15))
        db.merge(Product(product_name="laptop", quantity=0))
        db.merge(Product(product_name="headphones", quantity=25))

        db.flush()

        db.merge(Delivery(order_id="ORD101", delivery_date=date(2026, 11, 29)))
        db.merge(Delivery(order_id="ORD102", delivery_date=date(2026, 11, 25)))
        db.merge(Delivery(order_id="ORD103", delivery_date=date(2026, 12, 2)))

        db.commit()

        print("Sample data inserted successfully.")


if __name__ == "__main__":
    seed_data()
