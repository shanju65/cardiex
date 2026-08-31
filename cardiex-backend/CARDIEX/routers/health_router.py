from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth, database
from agents.risk_agent import RiskAgent

router = APIRouter(
    prefix="/health-profile",
    tags=["Health Profile"],
)

risk_agent = RiskAgent()

@router.post("/", response_model=schemas.HealthProfileResponse)
def create_health_profile(
    profile: schemas.HealthProfileCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    # Check if profile already exists for user
    existing_profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).first()
    
    # Calculate BMI
    bmi = profile.weight / ((profile.height / 100) ** 2) if profile.height > 0 else 0
    
    if existing_profile:
        # Update existing
        for key, value in profile.dict().items():
            setattr(existing_profile, key, value)
        existing_profile.bmi = bmi
        db.commit()
        db.refresh(existing_profile)
        saved_profile = existing_profile
    else:
        # Create new
        new_profile = models.HealthProfile(**profile.dict(), user_id=current_user.id, bmi=bmi)
        db.add(new_profile)
        db.commit()
        db.refresh(new_profile)
        saved_profile = new_profile
        
    profile_dict = profile.dict()
    profile_dict['bmi'] = bmi
    
    risk_result = risk_agent.assess(profile_dict)
    
    new_risk = models.RiskAssessment(
        user_id=current_user.id,
        risk_score=risk_result["risk_score"],
        risk_level=risk_result["risk_category"],
        explanation=risk_result["factors"] + [risk_result["explanation"]]
    )
    db.add(new_risk)
    db.commit()
    
    return saved_profile

@router.get("/", response_model=schemas.HealthProfileResponse)
def get_health_profile(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Health profile not found")
    return profile
