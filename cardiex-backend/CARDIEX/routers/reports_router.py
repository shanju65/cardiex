import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from database import get_db
from models import User, MedicalReport
from auth import get_current_user
from agents.ocr_agent import OCRAgent
import schemas
import models
from typing import Optional

router = APIRouter(prefix="/reports", tags=["Medical Reports"])
ocr_agent = OCRAgent()

from orchestrator.agent_router import AgentOrchestrator
orchestrator = AgentOrchestrator()

@router.post("/upload", response_model=schemas.MedicalReportResponse)
async def upload_report(
    file: UploadFile = File(...),
    profile_id: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Upload a medical report (image or PDF), extract data via AI, and update health trajectory.
    """
    contents = await file.read()
    
    try:
        extraction = ocr_agent.extract_medical_report(contents, file.content_type)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Extraction failed: {str(e)}")
        
    fake_path = f"/uploads/{uuid.uuid4()}_{file.filename}"
    extracted_data = extraction.get("extracted_data", {})
    abnormalities = extraction.get("abnormalities", [])
    
    # 1. Pipeline: Update Health Profile & Run Agents
    profile = db.query(models.HealthProfile).filter(
        models.HealthProfile.user_id == current_user.id,
        models.HealthProfile.profile_id == profile_id
    ).first()
    
    if profile and extracted_data:
        vitals_logged = False
        
        if "systolic_bp" in extracted_data:
            profile.systolic_bp = int(extracted_data["systolic_bp"])
            vitals_logged = True
        if "diastolic_bp" in extracted_data:
            profile.diastolic_bp = int(extracted_data["diastolic_bp"])
            vitals_logged = True
        if "heart_rate" in extracted_data:
            profile.heart_rate = int(extracted_data["heart_rate"]) # Treat as resting HR typically if from report
            profile.resting_heart_rate = profile.heart_rate
            vitals_logged = True
        if "cholesterol" in extracted_data:
            profile.cholesterol = int(extracted_data["cholesterol"])
        if "weight" in extracted_data:
            profile.weight = float(extracted_data["weight"])
            vitals_logged = True
            
        if vitals_logged:
            new_log = models.DailyHealthLog(
                user_id=current_user.id,
                profile_id=profile_id,
                systolic_bp=profile.systolic_bp,
                diastolic_bp=profile.diastolic_bp,
                heart_rate=profile.heart_rate,
                weight=profile.weight
            )
            db.add(new_log)
            
        # Re-run Risk Agent
        profile_dict = {
            "age": profile.age, "gender": profile.gender, "height": profile.height,
            "weight": profile.weight, "systolic_bp": profile.systolic_bp,
            "diastolic_bp": profile.diastolic_bp, "cholesterol": profile.cholesterol,
            "smoker": profile.smoker, "diabetes": profile.diabetes,
            "family_history": profile.family_history, "physical_activity": profile.physical_activity_level
        }
        risk_result = orchestrator.run_health_assessment(profile_dict)
        
        new_assessment = models.RiskAssessment(
            user_id=current_user.id,
            profile_id=profile_id,
            risk_score=risk_result["risk_score"],
            risk_level=risk_result["risk_category"],
            explanation=risk_result["explanation"]
        )
        db.add(new_assessment)
        
        # Auto-generate Alerts for Dashboard
        if abnormalities:
            for abn in abnormalities:
               alert = models.Alert(
                   user_id=current_user.id,
                   profile_id=profile_id,
                   message=f"Lab Report Flag: {abn}",
                   severity="High" if "high" in abn.lower() or "elevated" in abn.lower() or "critical" in abn.lower() else "Moderate",
                   type="Lab Report Abnormality"
               )
               db.add(alert)
               
    # 2. Save Medical Report
    new_report = MedicalReport(
        user_id=current_user.id,
        profile_id=profile_id,
        file_path=fake_path,
        file_name=file.filename,
        extracted_data=extracted_data,
        abnormalities=abnormalities,
        summary=extraction.get("summary", "")
    )
    
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    
    return new_report

@router.get("/analyze", response_model=list[schemas.MedicalReportResponse])
def get_reports(
    profile_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all analyzed reports for the user or a specific family profile.
    """
    query = db.query(MedicalReport).filter(MedicalReport.user_id == current_user.id)
    if profile_id:
        query = query.filter(MedicalReport.profile_id == profile_id)
    else:
        query = query.filter(MedicalReport.profile_id == None)
        
    return query.order_by(MedicalReport.created_at.desc()).all()
