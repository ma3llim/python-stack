from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float


items_db: dict[int, Item] = {
    1: Item(name="Laptop", price=55000.0),
    2: Item(name="Mouse", price=800.0),
    3: Item(name="Keyboard", price=1500.0),
}


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "FastAPI is running!"}


@app.get("/items", response_model=dict[int, Item])
def get_all_items() -> dict[int, Item]:
    return items_db


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]


@app.get("/search", response_model=dict[int, Item])
def search_items(max_price: float | None = None) -> dict[int, Item]:
    if max_price is None:
        return items_db
    return {
        item_id: item
        for item_id, item in items_db.items()
        if item.price <= max_price
    }

@app.get("/debug/request-info")
async def request_info(request: Request):
    """Inspect the raw request object"""
    return {
        "method": request.method,
        "url": str(request.url),
        "headers": dict(request._headers),
        "path_params": request.path_params,
        "query_params": dict(request.query_params),
    }


@app.get(
    "/orders/active",
    summary="Get Active Orders",
    description="Returns all orders that are currently being preared",
    tags=["orders"],
    response_description="List of active order objects",
    deprecated=False
)
def getActiveOrder():
    """This docstring also apprears in docs"""
    return {
        "active_orders":[
            {"id":1, "item":"Masala Dosa","status":"out_of_delivery"}
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)