from sqlalchemy.dialects.postgresql import insert
from models import Product
from db import SessionLocal

def save_products(products):
    """
    Сохраняет список товаров в базу PostgreSQL.
    Если товар с таким id уже есть — обновляет его.
    """
    session = SessionLocal()  # создаём сессию
    for product in products:
        stmt = insert(Product).values(
            id=product['id'],
            name=product['name'],
            price_basic=product["price_basic"],
            price_product=product["price_product"],
            rating=product["rating"],
            feedbacks=product["feedbacks"],
            total_quantity=product["total_quantity"]
        ).on_conflict_do_update(
            index_elements=['id'],
            set_={
                "name": product['name'],
                "price_basic": product["price_basic"],
                "price_product": product["price_product"],
                "rating": product["rating"],
                "feedbacks": product["feedbacks"],
                "total_quantity": product["total_quantity"]
            }
        )
        session.execute(stmt)
    session.commit()
    session.close()
