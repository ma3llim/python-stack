from pydantic import BaseModel, computed_field, Field


class Product(BaseModel):
    price: float
    quantity: int

    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity


class Booking(BaseModel):
    userid: int
    roomid: int
    nights: int = Field(..., ge=1)
    rate_per_night: float

    @computed_field
    @property
    def totalAmount(self) -> float:
        return self.nights * self.rate_per_night


booking = Booking(userid=1, roomid=1, nights=3, rate_per_night=400)

print(booking.totalAmount)
print(booking.model_dump())
print(booking.model_dump_json())
