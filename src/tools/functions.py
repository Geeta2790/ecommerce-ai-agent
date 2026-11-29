from src.database.connection import SessionLocal
from src.database.models import Order, Product, Delivery


def get_order_status(order_id: str):

    order_id = order_id.strip().upper()

    with SessionLocal() as db:

        order = db.get(Order, order_id)

        if not order:
            return {"error": "Order not found"}

        return {
            "order_id": order.order_id,
            "status": order.status
        }


def check_product_stock(product_name: str):

    product_name = product_name.strip().lower()

    with SessionLocal() as db:

        product = db.get(Product, product_name)

        if not product:
            return {"error": "Product not found"}

        return {
            "product": product.product_name,
            "available": product.quantity > 0,
            "quantity": product.quantity
        }


def get_delivery_date(order_id: str):

    order_id = order_id.strip().upper()

    with SessionLocal() as db:

        delivery = db.get(Delivery, order_id)

        if not delivery:
            return {"error": "Delivery not found"}

        return {
            "order_id": delivery.order_id,
            "delivery_date": delivery.delivery_date.isoformat()
        }
