from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User, DailyHealthLog, SymptomLog, RiskAssessment, Alert
from schemas import DailyHealthLogCreate, DailyHealthLogResponse, SymptomLogCreate
from auth import get_current_user
from orchestrator.agent_router import AgentOrchestrator
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta

orchestrator = AgentOrchestrator()

router = APIRouter(tags=["Health Metrics & Analysis"])


# ─────────────────────────────────────────────────────
# POST /metrics/log  →  Store health metric reading
# ─────────────────────────────────────────────────────
@router.post("/metrics/log", response_model=DailyHealthLogResponse)
def log_metric(
    log_data: DailyHealthLogCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Log a new health metric reading for the current user and check for anomalies."""
    new_log = DailyHealthLog(
        user_id=current_user.id,
        profile_id=log_data.profile_id,
        systolic_bp=log_data.systolic_bp,
        diastolic_bp=log_data.diastolic_bp,
        heart_rate=log_data.heart_rate,
        weight=log_data.weight
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    
    # Fetch recent logs for real-time anomaly detection
    query = db.query(DailyHealthLog).filter(DailyHealthLog.user_id == current_user.id)
    if log_data.profile_id:
        query = query.filter(DailyHealthLog.profile_id == log_data.profile_id)
    else:
        query = query.filter(DailyHealthLog.profile_id == None)
    
    recent_logs = query.order_by(DailyHealthLog.logged_at.asc()).limit(10).all()
    
    logs_dicts = [
        {
            "date": l.logged_at.isoformat(),
            "systolic_bp": l.systolic_bp,
            "diastolic_bp": l.diastolic_bp,
            "heart_rate": l.heart_rate,
            "weight": l.weight
        }
        for l in recent_logs
    ]
    
    anomaly_result = orchestrator.run_anomaly_detection(logs_dicts)
    warnings = []
    
    if anomaly_result and anomaly_result.get("anomaly_detected"):
        alert_msg = anomaly_result.get("message", "Anomaly detected.")
        alert_sev = anomaly_result.get("severity", "Moderate")
        alert_type = anomaly_result.get("type", "Unknown")
        
        new_alert = Alert(
            user_id=current_user.id,
            profile_id=log_data.profile_id,
            message=alert_msg,
            severity=alert_sev,
            type=alert_type
        )
        db.add(new_alert)
        db.commit()
        warnings.append(f"[{alert_sev}] {alert_type}: {alert_msg}")
    elif log_data.systolic_bp and log_data.systolic_bp >= 180:
        new_alert = Alert(
            user_id=current_user.id, 
            profile_id=log_data.profile_id,
            message="Hypertensive Crisis. Seek emergency care immediately.", 
            severity="Critical", 
            type="Hypertension"
        )
        db.add(new_alert)
        db.commit()
        warnings.append("CRITICAL: BP >= 180. Hypertensive Crisis. Seek emergency care immediately.")
    
    result = DailyHealthLogResponse.model_validate(new_log)
    
    # Attach any real-time warnings to the response as extra field
    if warnings:
        # Return with extra metadata as a plain dict temporarily
        return {
            **result.model_dump(),
            "realtime_alerts": warnings
        }
    
    return new_log


# ─────────────────────────────────────────────────────
# GET /metrics/analyze  →  Anomaly Agent detection
# ─────────────────────────────────────────────────────
@router.get("/metrics/analyze")
def analyze_metrics(
    days: int = 7,
    profile_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Trigger Anomaly Detection Agent against recent health logs."""
    cutoff = datetime.utcnow() - timedelta(days=days)
    query = db.query(DailyHealthLog).filter(
        DailyHealthLog.user_id == current_user.id,
        DailyHealthLog.logged_at >= cutoff
    )
    if profile_id:
        query = query.filter(DailyHealthLog.profile_id == profile_id)
    else:
        query = query.filter(DailyHealthLog.profile_id == None)
        
    logs = query.order_by(DailyHealthLog.logged_at.asc()).all()
    
    if not logs:
        return {
            "agent": "AnomalyDetectionAgent",
            "status": "Insufficient Data",
            "message": "Log at least 2 health readings to enable anomaly analysis.",
            "anomalies": []
        }
    
    # Convert to dicts for the agent
    logs_dicts = [
        {
            "date": log.logged_at.isoformat(),
            "systolic_bp": log.systolic_bp,
            "diastolic_bp": log.diastolic_bp,
            "heart_rate": log.heart_rate,
            "weight": log.weight
        }
        for log in logs
    ]
    
    result = orchestrator.run_anomaly_detection(logs_dicts)
    
    # Also check for critical real-time values in latest log
    critical_alerts = []
    latest = logs[-1]
    if latest.systolic_bp and latest.systolic_bp >= 180:
        critical_alerts.append({
            "type": "Hypertensive Crisis",
            "value": f"{latest.systolic_bp}/{latest.diastolic_bp} mmHg",
            "severity": "CRITICAL",
            "action": "Seek emergency medical care immediately."
        })
    if latest.heart_rate and latest.heart_rate > 120:
        critical_alerts.append({
            "type": "Tachycardia",
            "value": f"{latest.heart_rate} bpm",
            "severity": "HIGH",
            "action": "Contact your physician today."
        })
    
    return {
        "agent": "AnomalyDetectionAgent",
        "period": f"Last {days} days",
        "data_points": len(logs),
        "anomaly_result": result,
        "critical_alerts": critical_alerts,
        "trend_data": [
            {
                "date": log.logged_at.date().isoformat(),
                "systolic_bp": log.systolic_bp,
                "diastolic_bp": log.diastolic_bp,
                "heart_rate": log.heart_rate,
                "weight": log.weight
            }
            for log in logs
        ]
    }


# ─────────────────────────────────────────────────────
# POST /symptoms/analyze  →  Triage Agent dedicated endpoint
# ─────────────────────────────────────────────────────
class SymptomAnalysisRequest(BaseModel):
    symptoms: List[str]

@router.post("/symptoms/analyze")
def analyze_symptoms(
    req: SymptomAnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Trigger Symptom Triage Agent directly without storing a log."""
    latest_risk = db.query(RiskAssessment).filter(
        RiskAssessment.user_id == current_user.id
    ).order_by(RiskAssessment.created_at.desc()).first()
    
    risk_level = latest_risk.risk_level if latest_risk else "Low Risk"
    
    result = orchestrator.run_symptom_triage(req.symptoms, risk_context=risk_level)
    
    return {
        "agent": "SymptomTriageAgent",
        "input_symptoms": req.symptoms,
        "triage_result": result,
        "patient_risk_context": risk_level
    }
