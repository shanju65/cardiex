from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Dict, Any

import models, auth, database

router = APIRouter(
    prefix="/reports",
    tags=["Doctor Reports (Phase 4)"],
)

@router.get("/generate", response_model=Dict[str, Any])
def generate_doctor_report(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    """Aggregates all relevant user health data into a single structured payload for the frontend to render as a Doctor's PDF"""
    
    # 1. Profile & Risk
    profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).order_by(models.HealthProfile.created_at.desc()).first()
    risk = db.query(models.RiskAssessment).filter(models.RiskAssessment.user_id == current_user.id).order_by(models.RiskAssessment.created_at.desc()).first()
    
    # 2. Symptoms
    symptoms = db.query(models.SymptomLog).filter(models.SymptomLog.user_id == current_user.id).order_by(models.SymptomLog.created_at.desc()).limit(5).all()
    
    # 3. Medications
    medications = db.query(models.Medication).filter(models.Medication.user_id == current_user.id).all()
    
    # 4. Recent Metrics (Last 5 BP readings)
    metrics = db.query(models.HealthMetric).filter(
        models.HealthMetric.user_id == current_user.id,
        models.HealthMetric.metric_type == "blood_pressure"
    ).order_by(models.HealthMetric.recorded_at.desc()).limit(5).all()

    report = {
        "patient": {
            "name": current_user.name,
            "email": current_user.email,
        },
        "health_profile": profile.__dict__ if profile else None,
        "latest_risk_assessment": risk.__dict__ if risk else None,
        "recent_symptoms": [s.__dict__ for s in symptoms],
        "current_medications": [m.__dict__ for m in medications],
        "recent_vitals": [m.__dict__ for m in metrics]
    }

    # Clean up sqlalchemy state from dicts
    for section in ["health_profile", "latest_risk_assessment"]:
        if report[section] and "_sa_instance_state" in report[section]:
            del report[section]["_sa_instance_state"]
            
    for arr_section in ["recent_symptoms", "current_medications", "recent_vitals"]:
        for item in report[arr_section]:
            if "_sa_instance_state" in item:
                del item["_sa_instance_state"]

    return {
        "report_generated_at": str(models.func.now()),
        "data": report
    }
