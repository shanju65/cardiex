from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import User, RiskAssessment, DailyHealthLog, HealthProfile
from auth import get_current_user
from orchestrator.agent_router import AgentOrchestrator
from pydantic import BaseModel

orchestrator = AgentOrchestrator()

router = APIRouter(prefix="/ai", tags=["AI Conversational Agent"])

class ChatRequest(BaseModel):
    query: str

@router.post("/chat")
def chat_with_agent(req: ChatRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    RAG-based AI Chat endpoint.
    Builds full patient context from DB, then routes to the LLM Agent.
    Domain filter rejects non-health queries before any DB access.
    """
    context = {}
    
    # --- RAG Step 3a: Retrieve User Health Data ---
    latest_risk = db.query(RiskAssessment).filter(
        RiskAssessment.user_id == current_user.id
    ).order_by(RiskAssessment.created_at.desc()).first()
    
    if latest_risk:
        context["risk_summary"] = {
            "score": latest_risk.risk_score,
            "level": latest_risk.risk_level,
        }
        context["risk_category"] = latest_risk.risk_level
    
    # Latest vitals
    latest_log = db.query(DailyHealthLog).filter(
        DailyHealthLog.user_id == current_user.id
    ).order_by(DailyHealthLog.logged_at.desc()).first()
    
    if latest_log:
        context["health_summary"] = {
            "systolic_bp": latest_log.systolic_bp,
            "diastolic_bp": latest_log.diastolic_bp,
            "heart_rate": latest_log.heart_rate,
            "weight": latest_log.weight
        }
    
    # Health profile for additional context
    profile = db.query(HealthProfile).filter(
        HealthProfile.user_id == current_user.id
    ).first()
    
    if profile:
        context["health_profile"] = {
            "age": profile.age,
            "gender": profile.gender,
            "smoker": profile.smoker,
            "diabetes": profile.diabetes
        }
    
    # --- RAG Step 3-6: LLM Agent processes with domain filter ---
    response = orchestrator.run_ai_chat(req.query, context)
    
    return response

