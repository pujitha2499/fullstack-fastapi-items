from fastapi import FastAPI
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Item
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/items")
def get_items():
    db: Session = SessionLocal()
    items = db.query(Item).all()
    db.close()
    return items

@app.post("/items")
def add_item(item: dict):
    db: Session = SessionLocal()
    new_item = Item(name=item["name"])
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    db.close()
    return {"message": "Item added"}
