from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from mysite.database.db import SessionLocal
from mysite.database.models import Store
from mysite.database.schema import StoreInputSchema, StoreOutSchema

store_router = APIRouter(prefix="/stores")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@store_router.post("/", response_model=StoreOutSchema)
def create_store(store: StoreInputSchema, db: Session = Depends(get_db)):
    store_db = Store(**store.dict())
    db.add(store_db)
    db.commit()
    db.refresh(store_db)
    return store_db


# LIST
@store_router.get("/", response_model=List[StoreOutSchema])
def list_stores(db: Session = Depends(get_db)):
    return db.query(Store).all()


# DETAIL
@store_router.get("/{store_id}", response_model=StoreOutSchema)
def get_store(store_id: int, db: Session = Depends(get_db)):

    store = db.query(Store).filter(Store.id == store_id).first()

    if not store:
        raise HTTPException(status_code=404, detail="Store not found")

    return store


# UPDATE
@store_router.put("/{store_id}", response_model=StoreOutSchema)
def update_store(store_id: int, store: StoreInputSchema, db: Session = Depends(get_db)):

    store_db = db.query(Store).filter(Store.id == store_id).first()

    if not store_db:
        raise HTTPException(status_code=404, detail="Store not found")

    for key, value in store.dict().items():
        setattr(store_db, key, value)

    db.commit()
    db.refresh(store_db)

    return store_db


# DELETE
@store_router.delete("/{store_id}")
def delete_store(store_id: int, db: Session = Depends(get_db)):

    store_db = db.query(Store).filter(Store.id == store_id).first()

    if not store_db:
        raise HTTPException(status_code=404, detail="Store not found")

    db.delete(store_db)
    db.commit()

    return {"message": "Store deleted successfully"}