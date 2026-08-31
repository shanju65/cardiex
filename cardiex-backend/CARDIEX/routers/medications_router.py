import os
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from database import get_db
from models import User, Medication
from auth import get_current_user
from agents.ocr_agent import OCRAgent
import schemas
from typing import Optional

router = APIRouter(prefix="/medications", tags=["Medications"])
ocr_agent = OCRAgent()

@router.post("/add", response_model=schemas.MedicationResponse)
def add_medication(
    med: schemas.MedicationCreate, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    """
    Manually add a new medication.
    """
    new_med = Medication(
        user_id=current_user.id,
        profile_id=med.profile_id,
        name=med.name,
        dosage=med.dosage,
        frequency=med.frequency,
        time_of_intake=med.time_of_intake
    )
    db.add(new_med)
    db.commit()
    db.refresh(new_med)
    return new_med

@router.post("/upload", response_model=list[schemas.MedicationResponse])
async def upload_prescription(
    file: UploadFile = File(...),
    profile_id: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Upload a prescription file (image or PDF), extract medications via AI, and save them.
    """
    # Read file content
    contents = await file.read()
    
    # Extract using AI
    try:
        extracted_meds = ocr_agent.extract_prescription(contents, file.content_type)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Extraction failed: {str(e)}")
        
    if not extracted_meds: # empty list
        raise HTTPException(status_code=400, detail="No medications could be detected in the uploaded file.")
        
    saved_meds = []
    for m in extracted_meds:
        new_med = Medication(
            user_id=current_user.id,
            profile_id=profile_id,
            name=m.get('name', 'Unknown'),
            dosage=m.get('dosage', 'Unknown'),
            frequency=m.get('frequency', 'Unknown'),
            time_of_intake=m.get('time_of_intake', 'Unknown')
        )
        db.add(new_med)
        saved_meds.append(new_med)
        
    db.commit()
    for med in saved_meds:
        db.refresh(med)
        
    return saved_meds
    
@router.get("/list", response_model=list[schemas.MedicationResponse])
def get_medications(
    profile_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all medications for the user or a specific family profile.
    """
    query = db.query(Medication).filter(Medication.user_id == current_user.id)
    if profile_id:
        query = query.filter(Medication.profile_id == profile_id)
    else:
        query = query.filter(Medication.profile_id == None)
        
    return query.all()
