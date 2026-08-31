from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, auth, database

router = APIRouter(
    prefix="/medications",
    tags=["Medications (Phase 4)"],
)

@router.post("/", response_model=schemas.MedicationResponse)
def create_medication(
    medication: schemas.MedicationCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    db_med = models.Medication(**medication.model_dump(), user_id=current_user.id)
    db.add(db_med)
    db.commit()
    db.refresh(db_med)
    return db_med

@router.get("/", response_model=List[schemas.MedicationResponse])
def get_medications(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    return db.query(models.Medication).filter(models.Medication.user_id == current_user.id).all()

@router.delete("/{medication_id}")
def delete_medication(
    medication_id: str,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    db_med = db.query(models.Medication).filter(models.Medication.id == medication_id, models.Medication.user_id == current_user.id).first()
    if not db_med:
        raise HTTPException(status_code=404, detail="Medication not found")
    
    db.delete(db_med)
    db.commit()
    return {"message": "Medication deleted successfully"}
