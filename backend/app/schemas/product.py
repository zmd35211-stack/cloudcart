
from pydantic import BaseModel, ConfigDict


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    stock: int
    is_available: bool

    model_config = ConfigDict(from_attributes=True)
