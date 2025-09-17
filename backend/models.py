from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(60), unique=True, index=True)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False)
    category = Column(String, nullable=False)
    sku = Column(String, unique=True, nullable=True)
    image = Column(String, nullable=True)  # URL da imagem
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    total_final = Column(Float, nullable=False)
    date = Column(DateTime, default=datetime.utcnow)
    coupon_applied = Column(String, nullable=True)
    status = Column(String, default="pending")  # pending, completed, cancelled
