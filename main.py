from fastapi import FastAPI, Query, Depends
from sqlalchemy.orm import Session
from typing import List
from db import SessionLocal, engine, Base
from models import Product
from schemas import ProductSchema
from parser import parse_products
from save_to_db import save_products

# создаем таблицы, если их нет
Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoint для парсинга и сохранения
@app.post("/parse/")
def parse_and_save(search: str = "термопаста"):
    products = parse_products(search)
    save_products(products)
    return {"parsed": len(products)}

# Endpoint для получения товаров
@app.get("/products/", response_model=List[ProductSchema])
def read_products(search: str = Query("", description="Поиск по названию"), db: Session = Depends(get_db)):
    query = db.query(Product)
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))
    return query.all()
