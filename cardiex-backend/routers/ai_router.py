from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List

import models, auth, database
from ai.rag_engine import generate_rag_response

router = APIRouter(
    prefix="/ai",
    tags=["AI Cardio Assistant (RAG)"],
)

class AIChatRequest(BaseModel):
    message: str

class AIChatResponse(BaseModel):
    answer: str
    sources: List[str]
    warnings: List[str]

@router.post("/chat", response_model=AIChatResponse)
def ai_chat_endpoint(
    request: AIChatRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # 1. Fetch user data context
    health_profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).order_by(models.HealthProfile.created_at.desc()).first()
    risk_assessment = db.query(models.RiskAssessment).filter(models.RiskAssessment.user_id == current_user.id).order_by(models.RiskAssessment.created_at.desc()).first()
    symptoms = db.query(models.SymptomLog).filter(models.SymptomLog.user_id == current_user.id).order_by(models.SymptomLog.created_at.desc()).limit(1).all()
    medications = db.query(models.Medication).filter(models.Medication.user_id == current_user.id).all()
    metrics = db.query(models.HealthMetric).filter(models.HealthMetric.user_id == current_user.id).order_by(models.HealthMetric.recorded_at.desc()).limit(5).all()

    # 2. Call RAG Pipeline
    answer, sources, warnings = generate_rag_response(
        query=request.message,
        user_model=current_user,
        latest_health_profile=health_profile,
        recent_symptoms=symptoms,
        risk_assessment=risk_assessment,
        medications=medications,
        metrics=metrics
    )

    return AIChatResponse(
        answer=answer,
        sources=sources,
        warnings=warnings
    )
