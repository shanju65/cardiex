from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth, database, risk_engine

router = APIRouter(
    prefix="/health",
    tags=["Health & Risk Assessment"],
)

@router.post("/assess", response_model=schemas.RiskAssessmentResponse)
def create_health_profile_and_assess_risk(
    profile: schemas.HealthProfileCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    # Calculate BMI
    bmi = profile.weight / ((profile.height / 100) ** 2)
    
    # Store or update health profile
    existing_profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).first()
    if existing_profile:
        for key, value in profile.dict().items():
            setattr(existing_profile, key, value)
        existing_profile.bmi = bmi
    else:
        new_profile = models.HealthProfile(**profile.dict(), user_id=current_user.id, bmi=bmi)
        db.add(new_profile)
        
    # Calculate risk score based on the provided profile
    risk_result = risk_engine.calculate_risk_score(profile)
    
    # Store risk assessment
    new_assessment = models.RiskAssessment(
        user_id=current_user.id,
        risk_score=risk_result["risk_score"],
        risk_category=risk_result["risk_category"],
        recommendations=risk_result["recommendations"]
    )
    db.add(new_assessment)
    
    db.commit()
    db.refresh(new_assessment)
    
    return new_assessment

@router.get("/latest")
def get_latest_health_data(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).first()
    assessment = db.query(models.RiskAssessment).filter(models.RiskAssessment.user_id == current_user.id).order_by(models.RiskAssessment.created_at.desc()).first()
    
    if not profile or not assessment:
        raise HTTPException(status_code=404, detail="No health data found")
        
    return {
        "profile": {
             "age": profile.age,
             "gender": profile.gender,
             "height": profile.height,
             "weight": profile.weight,
             "systolic_bp": profile.systolic_bp,
             "diastolic_bp": profile.diastolic_bp,
             "cholesterol": profile.cholesterol,
             "smoker": profile.smoker,
             "diabetes": profile.diabetes,
             "family_history": profile.family_history,
             "physical_activity": profile.physical_activity,
             "resting_heart_rate": profile.resting_heart_rate,
             "bmi": profile.bmi
        },
        "assessment": {
             "risk_score": assessment.risk_score,
             "risk_category": assessment.risk_category,
             "recommendations": assessment.recommendations,
             "created_at": assessment.created_at
        }
    }
