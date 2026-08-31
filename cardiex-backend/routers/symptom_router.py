from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth, database, symptom_engine

router = APIRouter(
    prefix="/symptoms",
    tags=["Symptom Analysis & Emergency"],
)

@router.post("/analyze", response_model=schemas.SymptomReportResponse)
def analyze_symptoms_and_log(
    report: schemas.SymptomReportCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    if not report.symptoms:
        raise HTTPException(status_code=400, detail="No symptoms provided.")

    # 1. Run Triage Engine
    analysis_result = symptom_engine.analyze_symptoms(report.symptoms)
    urgency_level = analysis_result["urgency_level"]
    
    # 2. Save to Database
    new_log = models.SymptomLog(
        user_id=current_user.id,
        symptoms_reported=report.symptoms,
        urgency_level=urgency_level,
        analysis_result=analysis_result
    )
    
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    
    return new_log

@router.get("/hospitals/nearby")
def get_nearby_hospitals(
    lat: float, 
    lng: float,
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Mock endpoint for hospital proxying if needed to bypass frontend CORS restrictions.
    In Phase 2, relying primarily on frontend Google Maps Javascript API integration for mapping
    and routing. This endpoint serves as an alternative backend proxy.
    """
    return {
        "status": "success",
        "mock_hospitals": [
            {"name": "City General Cardiology", "lat": lat + 0.01, "lng": lng + 0.01, "distance": "1.2 km"},
            {"name": "Heart Center Medical", "lat": lat - 0.015, "lng": lng - 0.005, "distance": "2.1 km"},
        ]
    }
