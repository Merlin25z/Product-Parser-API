from sqlalchemy import Column, Integer, String, Float
from db import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price_basic = Column(Float)
    price_product = Column(Float)
    rating = Column(Float)
    feedbacks = Column(Integer)
    total_quantity = Column(Integer)
