from fastapi import FastAPI, Query, HTTPException
from .models import MenuItem, MenuResponse
from .data import menu_items
import uvicorn

app = FastAPI(title="Chai Poin Menu API", description="Read Only menu API")


@app.get("/")
def root():
    return {"message": "Welcome to chai point menu API"}


@app.get("/menu", response_model=MenuResponse)
def get_menu(
    category: str | None = Query(None, description="Filter by chai, snack or combo"),
):
    if category:
        filtered = [
            item for item in menu_items if item["category"].lower() == category.lower()
        ]
        if not filtered:
            raise HTTPException(
                status_code=404, detail=f"No item found in category: {category}"
            )
        items = [MenuItem.model_validate(item) for item in filtered]
    else:
        items = [MenuItem.model_validate(item) for item in menu_items]

    return MenuResponse(count=len(items), items=items)


@app.get("/menu/{item_id}", response_model=MenuItem)
def get_item(item_id: int):
    for item in menu_items:
        if item["id"] == item_id:
            return item

    raise HTTPException(
        status_code=404, detail=f"Menu Item wth id: {item_id} is not found"
    )


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
