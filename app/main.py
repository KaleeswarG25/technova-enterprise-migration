import os
import shutil
from pathlib import Path
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import get_db
from app.models import Customer, Product, Order

app = FastAPI(
    title="TechNova Retail Management System",
    version="1.0.0"
)

INSTANCE_ID = os.getenv("INSTANCE_ID", "on-prem-server-1")
STORAGE_PATH = Path(os.getenv("STORAGE_PATH", "/data/invoices"))
STORAGE_PATH.mkdir(parents=True, exist_ok=True)

@app.get("/")
def root():
    return {
        "company": "TechNova Retail Systems",
        "application": "Retail Management System",
        "instance": INSTANCE_ID,
        "environment": "ON_PREMISES"
    }

@app.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "healthy", "database": "connected", "instance": INSTANCE_ID}

@app.get("/customers")
def list_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()

@app.get("/products")
def list_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@app.get("/orders")
def list_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()

@app.post("/orders")
def create_order(customer_id: int, product_id: int, quantity: int, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.stock < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    
    total_amount = product.price * quantity
    product.stock -= quantity
    new_order = Order(
        customer_id=customer_id,
        product_id=product_id,
        quantity=quantity,
        total_amount=total_amount
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

@app.post("/invoices/upload")
def upload_invoice(file: UploadFile = File(...)):
    file_path = STORAGE_PATH / file.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"filename": file.filename, "saved_by": INSTANCE_ID}
