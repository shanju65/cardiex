from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, auth, database
from orchestrator.agent_router import AgentOrchestrator

orchestrator = AgentOrchestrator()

router = APIRouter(
    tags=["Risk Assessment"],
)

@router.post("/calculate-risk", response_model=schemas.RiskAssessmentResponse)
def calculate_risk(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    # Fetch health profile
    profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Health profile not found. Please create one first.")
    
    profile_data = {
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
        "physical_activity": profile.physical_activity_level
    }
    
    # Delegate to Orchestrator -> Risk Agent
    risk_result = orchestrator.run_health_assessment(profile_data)
    
    # Store result
    new_assessment = models.RiskAssessment(
        user_id=current_user.id,
        risk_score=risk_result["risk_score"],
        risk_level=risk_result["risk_category"],
        explanation=risk_result["explanation"]
    )
    
    db.add(new_assessment)
    db.commit()
    db.refresh(new_assessment)
    
    return new_assessment
