import os
import re
from decimal import Decimal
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
STORAGE_PATH = Path(os.getenv("STORAGE_PATH", "/data/invoices")).resolve()
STORAGE_PATH.mkdir(parents=True, exist_ok=True)

MAX_INVOICE_BYTES = 5 * 1024 * 1024  # 5 MB limit
SAFE_FILENAME_RE = re.compile(r"^[A-Za-z0-9._-]+$")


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
    if quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")

    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.stock < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    total_amount = Decimal(str(product.price)) * Decimal(quantity)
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


@app.get("/invoices")
def list_invoices():
    files = sorted(
        f.name for f in STORAGE_PATH.iterdir()
        if f.is_file() and f.suffix.lower() == ".pdf"
    )
    return {"instance": INSTANCE_ID, "count": len(files), "invoices": files}


@app.post("/invoices/upload")
async def upload_invoice(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")

    # Strip directory components to prevent path traversal
    safe_name = Path(file.filename).name
    if not SAFE_FILENAME_RE.match(safe_name) or not safe_name.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Invalid filename. Only alphanumeric PDF filenames (e.g., invoice-001.pdf) are allowed."
        )

    content = await file.read(MAX_INVOICE_BYTES + 1)
    if len(content) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")
    if len(content) > MAX_INVOICE_BYTES:
        raise HTTPException(status_code=413, detail="Invoice exceeds 5 MB size limit")

    # Validate PDF magic bytes
    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="Invalid PDF content")

    target_path = (STORAGE_PATH / safe_name).resolve()
    if target_path.parent != STORAGE_PATH:
        raise HTTPException(status_code=400, detail="Invalid storage path")

    target_path.write_bytes(content)
    return {
        "message": "Invoice uploaded",
        "filename": safe_name,
        "size_bytes": len(content),
        "saved_by": INSTANCE_ID
    }