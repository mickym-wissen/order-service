"""Order request/response schemas — Pydantic models (v1 compatible)."""
from pydantic import BaseModel, field_validator


class OrderItemSchema(BaseModel):
    product_id: str
    quantity: int
    unit_price: float

    @field_validator("quantity")
    @classmethod
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Quantity must be positive")
        return v

    @field_validator("unit_price")
    @classmethod
    def price_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Unit price must be positive")
        return v


class CreateOrderRequest(BaseModel):
    customer_id: str
    items: list[OrderItemSchema]
    shipping_address: str
    coupon_code: str | None = None


class OrderResponse(BaseModel):
    id: str
    customer_id: str
    status: str
    total: float
    created_at: str
