from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, get_db, Base
from models import Item
from schemas import ItemResponse

Base.metadata.create_all(bind=engine)  # buat tabel otomatis

app = FastAPI()

# Seed data awal agar database tidak kosong
@app.on_event("startup")
def seed_data():
    db = next(get_db())
    if db.query(Item).count() == 0:
        db.add_all([
            Item(name="Laptop", description="High-performance laptop"),
            Item(name="Mouse", description="Wireless mouse"),
            Item(name="Keyboard", description="Mechanical keyboard"),
        ])
        db.commit()

@app.get("/items/", response_model=list[ItemResponse])
def read_items(db: Session = Depends(get_db)):
    return db.query(Item).all()

@app.get("/items/{item_id}", response_model=ItemResponse)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
