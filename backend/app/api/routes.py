
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.product import Product
from app.models.order import Order
from app.schemas.product import ProductResponse
from app.schemas.order import OrderCreate, OrderResponse


router = APIRouter()


# Get all products
@router.get("/products", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):

    products = db.query(Product).all()

    return products


# Create an order
@router.post("/orders", response_model=OrderResponse)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(
        Product.id == order.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if not product.is_available or product.stock < order.quantity:
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock or product unavailable"
        )

    total_price = product.price * order.quantity

    new_order = Order(
        product_id=product.id,
        quantity=order.quantity,
        total_price=total_price,
        status="PLACED"
    )

    product.stock -= order.quantity

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order


# Get order details
@router.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order

# Search products by name
@router.get("/products/search", response_model=list[ProductResponse])
def search_products(
    name: str,
    db: Session = Depends(get_db)
):
    products = db.query(Product).filter(
        Product.name.ilike(f"%{name}%")
    ).all()

    return products
