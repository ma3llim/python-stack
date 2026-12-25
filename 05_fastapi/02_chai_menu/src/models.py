from pydantic import BaseModel


class MenuItem(BaseModel):
    id: int
    name: str
    category: str
    description: str
    amount: float
    available: bool = True


class MenuResponse(BaseModel):
    success: bool = True
    count: int
    items: list[MenuItem]
