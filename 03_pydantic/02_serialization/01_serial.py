from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime


class Address(BaseModel):
    street: str
    city: str
    zip_code: str


class User(BaseModel):
    id: str
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str]

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.strftime("%d-%m-%y %H:%M:SS")}
    )


user = User(
    id="101",
    name="Sameer",
    email="sameer@gmail.com",
    createdAt=datetime(2026, 3, 15, 14, 45, 30),
    address=Address(street="something", city="Hyderabad", zip_code="500005"),
    is_active=False,
    tags=["Premium", "subscriber"],
)

print(f"User: {user}")
print("=" * 45)

print(f"Python Dict: {user.model_dump()}")
print("=" * 45)
print(f"Json: {user.model_dump_json()}")
