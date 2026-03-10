from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from mysite.database.db import SessionLocal
from mysite.database.models import Courier
from mysite.database.schema import CourierInputSchema, CourierOutSchema

courier_router = APIRouter(prefix="/couriers")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@courier_router.post("/", response_model=CourierOutSchema)
def create_courier(courier: CourierInputSchema, db: Session = Depends(get_db)):
    courier_db = Courier(**courier.dict())
    db.add(courier_db)
    db.commit()
    db.refresh(courier_db)
    return courier_db


# LIST
@courier_router.get("/", response_model=List[CourierOutSchema])
def list_couriers(db: Session = Depends(get_db)):
    return db.query(Courier).all()


# DETAIL
@courier_router.get("/{courier_id}", response_model=CourierOutSchema)
def get_courier(courier_id: int, db: Session = Depends(get_db)):

    courier = db.query(Courier).filter(Courier.id == courier_id).first()

    if not courier:
        raise HTTPException(status_code=404, detail="Courier not found")

    return courier


# UPDATE
@courier_router.put("/{courier_id}", response_model=CourierOutSchema)
def update_courier(courier_id: int, courier: CourierInputSchema, db: Session = Depends(get_db)):

    courier_db = db.query(Courier).filter(Courier.id == courier_id).first()

    if not courier_db:
        raise HTTPException(status_code=404, detail="Courier not found")

    for key, value in courier.dict().items():
        setattr(courier_db, key, value)

    db.commit()
    db.refresh(courier_db)

    return courier_db


# DELETE
@courier_router.delete("/{courier_id}")
def delete_courier(courier_id: int, db: Session = Depends(get_db)):

    courier_db = db.query(Courier).filter(Courier.id == courier_id).first()

    if not courier_db:
        raise HTTPException(status_code=404, detail="Courier not found")

    db.delete(courier_db)
    db.commit()

    return {"message": "Courier deleted successfully"}