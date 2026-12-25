from pydantic import BaseModel
from typing import List, Dict, Optional, Any


class Cart(BaseModel):
    user_id: int
    items: List[str]
    quantities: Dict[str, int]
    description: Optional[str] = None


cart_data: dict[str, Any] = {
    "user_id": 123,
    "items": ["Laptop", "Mouse"],
    "quantities": {"laptop": 1, "mouse": 2},
}

cart = Cart(**cart_data)

print(cart)
