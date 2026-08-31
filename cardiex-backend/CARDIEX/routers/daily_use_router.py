from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import User, DailyHealthLog, SymptomLog, RiskAssessment
from schemas import DailyHealthLogCreate, DailyHealthLogResponse, SymptomLogCreate, SymptomLogResponse
from auth import get_current_user
from orchestrator.agent_router import AgentOrchestrator

orchestrator = AgentOrchestrator()

router = APIRouter(prefix="/daily", tags=["Daily Use"])

@router.post("/health", response_model=DailyHealthLogResponse)
def log_daily_health(log_data: DailyHealthLogCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    new_log = DailyHealthLog(
        user_id=current_user.id,
        systolic_bp=log_data.systolic_bp,
        diastolic_bp=log_data.diastolic_bp,
        heart_rate=log_data.heart_rate,
        weight=log_data.weight
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return new_log

@router.post("/symptoms", response_model=SymptomLogResponse)
def log_symptoms(log_data: SymptomLogCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Fetch Risk Context for Agent
    latest_risk = db.query(RiskAssessment).filter(RiskAssessment.user_id == current_user.id).order_by(RiskAssessment.created_at.desc()).first()
    risk_level_str = latest_risk.risk_level if latest_risk else "Low Risk"
    
    # Delegate to Orchestrator -> Triage Agent
    triage_result = orchestrator.run_symptom_triage(log_data.symptoms, risk_context=risk_level_str)

    new_log = SymptomLog(
        user_id=current_user.id,
        symptoms=log_data.symptoms,
        severity=triage_result["urgency"]
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    
    return new_log
