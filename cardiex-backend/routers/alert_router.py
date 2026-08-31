from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

import models, schemas, auth, database

router = APIRouter(
    prefix="/alerts",
    tags=["Smart Alerts"],
)

@router.get("/", response_model=List[schemas.AlertResponse])
def get_user_alerts(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    return db.query(models.Alert).filter(
        models.Alert.user_id == current_user.id
    ).order_by(models.Alert.created_at.desc()).all()

@router.put("/{alert_id}/read", response_model=schemas.AlertResponse)
def mark_alert_read(
    alert_id: str,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    alert = db.query(models.Alert).filter(
        models.Alert.id == alert_id,
        models.Alert.user_id == current_user.id
    ).first()
    
    if alert:
        alert.is_read = True
        db.commit()
        db.refresh(alert)
        
    return alert
