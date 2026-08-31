from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Dict, Any
from datetime import datetime, timedelta

import models, auth, database

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics (Phase 4)"],
)

@router.get("/trends", response_model=Dict[str, Any])
def get_health_trends(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    # Fetch user's metrics from the last 30 days
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    recent_metrics = db.query(models.HealthMetric).filter(
        models.HealthMetric.user_id == current_user.id,
        models.HealthMetric.recorded_at >= thirty_days_ago
    ).order_by(models.HealthMetric.recorded_at.asc()).all()

    trends = {
        "blood_pressure": [],
        "heart_rate": [],
        "weight": []
    }

    # Group and analyze
    for m in recent_metrics:
        if m.metric_type == "blood_pressure":
            try:
                sys, dia = map(int, m.value.split("/"))
                trends["blood_pressure"].append({"date": m.recorded_at.isoformat(), "systolic": sys, "diastolic": dia})
            except Exception:
                pass
        elif m.metric_type in ["heart_rate", "weight"]:
            try:
                trends[m.metric_type].append({"date": m.recorded_at.isoformat(), "value": float(m.value)})
            except Exception:
                pass

    return {
        "message": "Trend data compiled successfully",
        "data": trends
    }
