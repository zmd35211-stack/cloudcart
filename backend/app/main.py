
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine, SessionLocal
from app.models.product import Product
from app.models.order import Order
from app.api.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create database tables
    Base.metadata.create_all(bind=engine)

    # Insert sample products
    db = SessionLocal()

    try:
        if db.query(Product).count() == 0:

            products = [
                Product(
                    name="Laptop",
                    description="Business laptop",
                    price=55000,
                    stock=10
                ),
                Product(
                    name="Smartphone",
                    description="Android smartphone",
                    price=25000,
                    stock=20
                ),
                Product(
                    name="Headphones",
                    description="Wireless headphones",
                    price=2500,
                    stock=30
                )
            ]

            db.add_all(products)
            db.commit()

    finally:
        db.close()

    yield


app = FastAPI(
    title="CloudCart API",
    description="E-Commerce Backend Application",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def root():

    return {
        "message": "Welcome to CloudCart API",
        "status": "running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "CloudCart"
    }


app.include_router(
    router,
    prefix="/api/v1",
    tags=["E-Commerce"]
)
