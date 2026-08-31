from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Health Profile Schemas
class HealthProfileBase(BaseModel):
    age: int
    gender: str
    height: float
    weight: float
    systolic_bp: int
    diastolic_bp: int
    cholesterol: int
    smoker: bool
    diabetes: bool
    family_history: bool
    physical_activity: str
    resting_heart_rate: int

class HealthProfileCreate(HealthProfileBase):
    pass

class HealthProfileResponse(HealthProfileBase):
    id: str
    user_id: str
    bmi: float
    created_at: datetime

    class Config:
        from_attributes = True

# Risk Assessment Schemas
class RiskAssessmentBase(BaseModel):
    pass

class RiskAssessmentCreate(RiskAssessmentBase):
    pass

class RiskAssessmentResponse(BaseModel):
    id: str
    user_id: str
    risk_score: int
    risk_category: str
    recommendations: List[str]
    created_at: datetime

    class Config:
        from_attributes = True

# Symptom Schemas
class SymptomReportCreate(BaseModel):
    symptoms: List[str]

class SymptomReportResponse(BaseModel):
    id: str
    user_id: str
    symptoms_reported: List[str]
    urgency_level: str
    analysis_result: dict
    created_at: datetime

    class Config:
        from_attributes = True

# Phase 4 Schemas

class MedicationCreate(BaseModel):
    name: str
    dosage: str
    frequency: str
    start_date: datetime
    end_date: Optional[datetime] = None
    reminder_time: Optional[str] = None

class MedicationResponse(MedicationCreate):
    id: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True

class HealthMetricCreate(BaseModel):
    metric_type: str
    value: str
    unit: str

class HealthMetricResponse(HealthMetricCreate):
    id: str
    user_id: str
    recorded_at: datetime

    class Config:
        from_attributes = True

class AlertResponse(BaseModel):
    id: str
    user_id: str
    alert_type: str
    message: str
    severity: str
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True

class FamilyMemberCreate(BaseModel):
    name: str
    age: int
    relationship_type: str
    health_profile_id: Optional[str] = None

class FamilyMemberResponse(FamilyMemberCreate):
    id: str
    owner_user_id: str
    created_at: datetime

    class Config:
        from_attributes = True
