from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import User, RiskAssessment, DailyHealthLog, SymptomLog, Alert
from auth import get_current_user
from datetime import datetime, timedelta

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/")
def get_dashboard_data(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # 1. Latest Risk Score
    latest_risk = db.query(RiskAssessment).filter(RiskAssessment.user_id == current_user.id).order_by(RiskAssessment.created_at.desc()).first()
    
    # 2. Health Summary (latest daily log)
    latest_health = db.query(DailyHealthLog).filter(DailyHealthLog.user_id == current_user.id).order_by(DailyHealthLog.logged_at.desc()).first()
    
    # 3. Recent Symptoms
    recent_symptoms = db.query(SymptomLog).filter(SymptomLog.user_id == current_user.id).order_by(SymptomLog.logged_at.desc()).limit(3).all()

    # 4. Recent Alerts
    recent_alerts = db.query(Alert).filter(Alert.user_id == current_user.id).order_by(Alert.created_at.desc()).limit(5).all()

    return {
        "risk_summary": {
            "score": latest_risk.risk_score if latest_risk else None,
            "level": latest_risk.risk_level if latest_risk else "Unknown",
            "last_assessed": latest_risk.created_at.isoformat() if latest_risk else None
        },
        "health_summary": {
            "systolic_bp": latest_health.systolic_bp if latest_health else None,
            "diastolic_bp": latest_health.diastolic_bp if latest_health else None,
            "heart_rate": latest_health.heart_rate if latest_health else None,
            "weight": latest_health.weight if latest_health else None,
            "last_logged": latest_health.logged_at.isoformat() if latest_health else None
        },
        "recent_symptoms": [
            {
                "severity": s.severity,
                "logged_at": s.logged_at.isoformat()
            } for s in recent_symptoms
        ],
        "recent_alerts": [
            {
                "id": a.id,
                "message": a.message,
                "severity": a.severity,
                "type": a.type,
                "created_at": a.created_at.isoformat(),
                "is_read": a.is_read
            } for a in recent_alerts
        ],
        "quick_actions": [
            {"label": "Log Symptoms", "endpoint": "/daily/symptoms"},
            {"label": "Track Metrics", "endpoint": "/daily/health"},
            {"label": "AI Chat", "endpoint": "/daily/chat"},
            {"label": "Emergency", "endpoint": "/emergency/trigger"}
        ]
    }
