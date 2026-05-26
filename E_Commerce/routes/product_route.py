from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db
from schema.product_schema import CreateProduct, ProductResponse, UpdateProduct
from model.product_model import Product

router = APIRouter()

@router.post("/", response_model=ProductResponse)
def create_product(product:CreateProduct,db:Session=Depends(get_db)):
    new_product = Product(id = product.id, name = product.name, description = product.description, price = product.price, stock = product.stock, categories = product.categories)
    product = db.query(Product).filter(Product.id == new_product.id).first()
    if product:
        raise HTTPException(status_code=400, detail="Product already exists")

    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.get('/', response_model=List[ProductResponse])
def get_products(db:Session=Depends(get_db)):
    products = db.query(Product).all()

    return products

@router.get('/{id}', response_model=ProductResponse)
def get_product(id: int, db:Session=Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@router.put('/{id}', response_model=ProductResponse)
def update_product(id:int, product:UpdateProduct, db:Session=Depends(get_db)):
    db_product = db.query(Product).filter(Product.id == id).first()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    updated_product = product.model_dump()
    for field, value in updated_product.items():
        setattr(db_product, field, value)

    db.commit()
    db.refresh(db_product)

    return db_product


@router.delete("/{id}")
def delete_product(id:int, db:Session=Depends(get_db)):
    db_product = db.query(Product).filter(Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(db_product)
    return {"message" : "Product deleted successfully"}


@router.get('/filter/products', response_model=List[ProductResponse])
def get_products(categories : str = Query(description="sort by category"), price : float =Query(description="sort by price") ,db:Session=Depends(get_db)):

    data = db.query(Product).filter(Product.categories == categories or Product.price <= price).all()
    if not data:
        return []

    return data