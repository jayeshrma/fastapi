from fastapi import FastAPI, Query, HTTPException
from models import MenuItem, MenuResponse
from data import menu_items

app = FastAPI(
    title="Chai point menu",
    description="Read only menu for mobile and kiosk Display"
)

@app.get("/")
def root():
    return{"message":"Welcome to Chai Menu API"}


@app.get("/menu", response_model=MenuResponse)
def get_menu(category: str | None = Query(None, description="Filter by category")):
    
    if category:
        filtered = [item for item in menu_items if item["category"]== category.lower()]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"No item found with category: {category}")
        return MenuResponse(count=len(filtered),items=filtered)
    return MenuResponse(count=len(menu_items), items=menu_items)

@app.get("/menu/{item_id}", response_model=MenuItem)
def get_item(item_id: int): # Converting string query to integer
    for item in menu_items:
        if item["id"]==item_id:
            return item
    raise HTTPException(status_code=404, detail=f"Item with id : {item_id} not found")

    