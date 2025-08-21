from pydantic import BaseModel

class ProductSchema(BaseModel):
    id: int
    name: str
    price_basic: float
    price_product: float
    rating: float
    feedbacks: int
    total_quantity: int

    class Config:
        orm_mode = True
