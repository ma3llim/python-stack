from pydantic import BaseModel, field_validator
from typing import Any


class Person(BaseModel):
    first_name: str
    last_name: str

    @field_validator("first_name", "last_name")
    def names_must_be_capitalize(cls, v: str):
        if not v.istitle():
            raise ValueError("Names must be capitilized")

        return v


class User(BaseModel):
    email: str

    @field_validator("email")
    def normalize_email(cls, v: str):
        return v.lower().strip()


class Product(BaseModel):
    price: float

    @field_validator("price", mode="before")
    def parse_price(cls, v: Any):
        if isinstance(v, str):
            return float(v.replace("$", "").replace(",", ""))

        return v
