from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from models import Base, Product, Order
from database import engine, get_db
import uvicorn
from pydantic import BaseModel

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Loja Escolar API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int
    category: str
    sku: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int

    class Config:
        orm_mode = True

class OrderItem(BaseModel):
    product_id: int
    quantity: int

class OrderCreate(BaseModel):
    items: List[OrderItem]
    coupon: Optional[str] = None

# Valid coupon codes and their discount percentages
COUPONS = {
    "ALUNO10": 0.10,  # 10% off
    "MATERIAL20": 0.20,  # 20% off
    "VOLTA_AULAS": 0.15,  # 15% off
}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/produtos", response_model=List[ProductResponse])
async def list_products(
    search: Optional[str] = None,
    category: Optional[str] = None,
    sort: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Product)
    
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))
    if category:
        query = query.filter(Product.category == category)
    
    if sort:
        if sort == "price_asc":
            query = query.order_by(Product.price.asc())
        elif sort == "price_desc":
            query = query.order_by(Product.price.desc())
        elif sort == "name":
            query = query.order_by(Product.name.asc())
    
    return query.all()

@app.post("/produtos", response_model=ProductResponse)
async def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.get("/produtos/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return product

@app.put("/produtos/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, product: ProductCreate, db: Session = Depends(get_db)):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    for key, value in product.dict().items():
        setattr(db_product, key, value)
    
    db.commit()
    db.refresh(db_product)
    return db_product

@app.delete("/produtos/{product_id}")
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    db.delete(product)
    db.commit()
    return {"message": "Produto removido com sucesso"}

@app.post("/carrinho/confirmar")
async def checkout(order: OrderCreate, db: Session = Depends(get_db)):
    total = 0
    # Verificar produtos e estoque
    for item in order.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Produto {item.product_id} não encontrado")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Estoque insuficiente para {product.name}")
        total += product.price * item.quantity

    # Aplicar cupom se fornecido
    discount = 0
    if order.coupon:
        if order.coupon not in COUPONS:
            raise HTTPException(status_code=400, detail="Cupom inválido")
        discount = total * COUPONS[order.coupon]
        total -= discount

    # Criar pedido
    new_order = Order(
        total_final=total,
        coupon_applied=order.coupon if order.coupon else None
    )
    db.add(new_order)

    # Atualizar estoque
    for item in order.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        product.stock -= item.quantity

    db.commit()

    return {
        "message": "Pedido realizado com sucesso",
        "order_id": new_order.id,
        "total": total,
        "discount_applied": discount
    }

@app.get("/cupons/validar/{code}")
async def validate_coupon(code: str):
    if code in COUPONS:
        return {"valid": True, "discount": COUPONS[code] * 100}
    return {"valid": False}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
