from database import SessionLocal
from models import Product, Base
from database import engine
import random

# Recria as tabelas
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

# Produtos com detalhes realistas
products_data = [
    {
        "name": "Caderno Universitário",
        "description": "Caderno 10 matérias, capa dura, 200 folhas pautadas",
        "price": 25.90,
        "stock": 50,
        "category": "Material Escolar",
        "image": "https://images.unsplash.com/photo-1517842645767-c639042777db?w=400&h=300&fit=crop",
        "sku": "CAD-UNI-001"
    },
    {
        "name": "Mochila Escolar",
        "description": "Mochila resistente com compartimento para notebook, material impermeável",
        "price": 149.90,
        "stock": 30,
        "category": "Mochilas",
        "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=300&fit=crop",
        "sku": "MCH-ESC-001"
    },
    {
        "name": "Kit Canetas Coloridas",
        "description": "Conjunto com 12 canetas coloridas de ponta fina",
        "price": 22.50,
        "stock": 100,
        "category": "Material Escolar",
        "image": "https://images.unsplash.com/photo-1581682261688-087b1524aa87?w=400&h=300&fit=crop",
        "sku": "KIT-CAN-001"
    },
    {
        "name": "Calculadora Científica",
        "description": "Calculadora com funções científicas, 417 funções",
        "price": 85.90,
        "stock": 20,
        "category": "Eletrônicos",
        "image": "https://images.unsplash.com/photo-1618519764620-7403abdbdfe9?w=400&h=300&fit=crop",
        "sku": "CAL-CIE-001"
    },
    {
        "name": "Estojo Escolar",
        "description": "Estojo com 3 compartimentos e zíper reforçado",
        "price": 35.90,
        "stock": 45,
        "category": "Material Escolar",
        "image": "https://images.unsplash.com/photo-1522244451342-a41bf8a13d73?w=400&h=300&fit=crop",
        "sku": "EST-ESC-001"
    },
    {
        "name": "Kit Lápis 6B",
        "description": "Conjunto com 6 lápis para desenho artístico",
        "price": 28.90,
        "stock": 60,
        "category": "Material Escolar",
        "image": "https://images.unsplash.com/photo-1603188096233-f8164e9657f7?w=400&h=300&fit=crop",
        "sku": "LAP-6B-001"
    },
    {
        "name": "Caderno de Desenho",
        "description": "Caderno espiral com 50 folhas, papel 150g/m²",
        "price": 19.90,
        "stock": 40,
        "category": "Material Escolar",
        "image": "https://images.unsplash.com/photo-1506784926709-22f1ec395907?w=400&h=300&fit=crop",
        "sku": "CAD-DES-001"
    },
    {
        "name": "Régua 30cm",
        "description": "Régua transparente de acrílico com escala em cm e polegadas",
        "price": 5.90,
        "stock": 150,
        "category": "Material Escolar",
        "image": "https://images.unsplash.com/photo-1583485088034-697b5bc54ccd?w=400&h=300&fit=crop",
        "sku": "REG-30-001"
    }
]

def create_sample_products():
    db = SessionLocal()
    try:
        for product_data in products_data:
            product = Product(**product_data)
            db.add(product)
        db.commit()
        print("Produtos de exemplo criados com sucesso!")
    except Exception as e:
        print(f"Erro ao criar produtos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_products()
