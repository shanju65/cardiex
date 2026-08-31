from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

import models, schemas, auth, database

router = APIRouter(
    prefix="/metrics",
    tags=["Health Metrics (Phase 4)"],
)

@router.post("/", response_model=schemas.HealthMetricResponse)
def log_metric(
    metric: schemas.HealthMetricCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    db_metric = models.HealthMetric(**metric.model_dump(), user_id=current_user.id)
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    
    # Simple Smart Alert Check (e.g. Systolic BP > 140)
    if metric.metric_type == "blood_pressure":
        try:
            systolic = int(metric.value.split('/')[0])
            if systolic > 140:
                alert = models.Alert(
                    user_id=current_user.id,
                    alert_type="high_blood_pressure",
                    message=f"Warning: Your latest blood pressure reading ({metric.value}) is elevated. Monitor closely.",
                    severity="Warning",
                    is_read=False
                )
                db.add(alert)
                db.commit()
        except:
            pass # Ignore parsing errors for now
            
    return db_metric

@router.get("/", response_model=List[schemas.HealthMetricResponse])
def get_metrics(
    metric_type: str = None,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    query = db.query(models.HealthMetric).filter(models.HealthMetric.user_id == current_user.id)
    if metric_type:
        query = query.filter(models.HealthMetric.metric_type == metric_type)
        
    return query.order_by(models.HealthMetric.recorded_at.desc()).all()
