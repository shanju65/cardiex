from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import User, DailyHealthLog
from auth import get_current_user
from datetime import datetime, timedelta
from orchestrator.agent_router import AgentOrchestrator
from typing import Optional

orchestrator = AgentOrchestrator()

router = APIRouter(prefix="/intelligence", tags=["Long-Term Intelligence"])

@router.get("/trends")
def get_health_trends(
    days: int = 7, 
    profile_id: Optional[str] = None,
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    
    query = db.query(DailyHealthLog).filter(
        DailyHealthLog.user_id == current_user.id,
        DailyHealthLog.logged_at >= cutoff_date
    )
    if profile_id:
        query = query.filter(DailyHealthLog.profile_id == profile_id)
    else:
        query = query.filter(DailyHealthLog.profile_id == None)
        
    logs = query.order_by(DailyHealthLog.logged_at.asc()).all()
    
    if not logs:
        return {"message": "Not enough data for trend analysis."}
    
    return {
        "period": f"Last {days} days",
        "data_points": len(logs),
        "trends": [
            {
                "date": log.logged_at.date().isoformat(),
                "systolic_bp": log.systolic_bp,
                "diastolic_bp": log.diastolic_bp,
                "heart_rate": log.heart_rate,
                "weight": log.weight
            } for log in logs
        ]
    }

@router.get("/anomalies")
def detect_anomalies(
    profile_id: Optional[str] = None,
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    # Advanced Anomaly Logic: Scan last 7 logs
    query = db.query(DailyHealthLog).filter(DailyHealthLog.user_id == current_user.id)
    if profile_id:
        query = query.filter(DailyHealthLog.profile_id == profile_id)
    else:
        query = query.filter(DailyHealthLog.profile_id == None)
        
    logs = query.order_by(DailyHealthLog.logged_at.desc()).limit(7).all()
    logs.reverse() # Oldest to newest for sequence scanning
    
    alerts = []
    
    # Delegate to Orchestrator -> Anomaly Agent
    # We turn SQLAlchemy objects into dicts for the generic agent interface
    health_logs_dicts = [
        {
            "date": log.logged_at.isoformat(),
            "systolic_bp": log.systolic_bp,
            "diastolic_bp": log.diastolic_bp,
            "heart_rate": log.heart_rate,
            "weight": log.weight
        }
        for log in logs
    ]
    
    anomalies = orchestrator.run_anomaly_detection(health_logs_dicts)
    
    if anomalies:
        for a in anomalies:
            alerts.append(f"Clinical Alert [{a['severity']}] - {a['type']}: {a['message']}")
    else:
        alerts.append("No active anomalies or adverse patterns detected in your recent vitals.")
        
    return {
        "user_id": current_user.id,
        "insights_and_alerts": alerts
    }
