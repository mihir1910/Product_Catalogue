import asyncio
from pydantic import BaseModel, Field
from fastapi import FastAPI, Request, Response, HTTPException

app = FastAPI()

PRODUCTS = {
    1: {
        "id": 1,
        "title": "Essence Mascara Lash Princess",
        "price": 9.99,
        "stock": 99,
        "cost_price": 4.20,
    },
    2: {
        "id": 2,
        "title": "Eyeshadow Palette with Mirror",
        "price": 19.99,
        "stock": 34,
        "cost_price": 9.50,
    },
}


class Dimension(BaseModel):
    length: float = Field(..., description="Length of the product in centimeters")
    width: float = Field(..., description="Width of the product in centimeters")
    height: float = Field(..., description="Height of the product in centimeters")


class ProductCreate(BaseModel):
    title: str = Field(..., description="Title of the product")
    price: float = Field(..., description="Price of the product")
    stock: int = Field(..., description="Stock quantity of the product")
    cost_price: float = Field(..., description="Cost price of the product")
    dimensions: Dimension = Field(..., description="Dimensions of the product")


class ProductOut(BaseModel):
    id: int
    title: str
    price: float
    stock: int
    dimensions: Dimension


@app.get("/products/{product_id}", response_model=ProductOut)
async def get_product(product_id: int):
    await asyncio.sleep(3)  # Simulate a delay in fetching product data
    if product_id not in PRODUCTS:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    return PRODUCTS[product_id]


@app.post("/products/", response_model=ProductOut)
async def create_product(product: ProductCreate):
    new_id = max(PRODUCTS, default=0) + 1
    PRODUCTS[new_id] = {"id": new_id, **product.model_dump()}
    return PRODUCTS[new_id]
