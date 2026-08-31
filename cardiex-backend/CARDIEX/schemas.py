from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    full_name: str
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., max_length=72)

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
    profile_id: Optional[str] = None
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
    physical_activity_level: str
    current_medications: Optional[str] = None
    resting_heart_rate: Optional[int] = None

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
    profile_id: Optional[str] = None
    risk_score: int
    risk_level: str
    explanation: List[str]
    created_at: datetime

    class Config:
        from_attributes = True

# Daily Use Schemas
class DailyHealthLogBase(BaseModel):
    profile_id: Optional[str] = None
    systolic_bp: Optional[int] = None
    diastolic_bp: Optional[int] = None
    heart_rate: Optional[int] = None
    weight: Optional[float] = None

class DailyHealthLogCreate(DailyHealthLogBase):
    pass

class DailyHealthLogResponse(DailyHealthLogBase):
    id: str
    user_id: str
    logged_at: datetime

    class Config:
        from_attributes = True

class SymptomLogBase(BaseModel):
    symptoms: List[str]

class SymptomLogCreate(SymptomLogBase):
    pass

class SymptomLogResponse(SymptomLogBase):
    id: str
    user_id: str
    profile_id: Optional[str] = None
    severity: str
    logged_at: datetime

    class Config:
        from_attributes = True

# Alert Schemas
class AlertBase(BaseModel):
    profile_id: Optional[str] = None
    message: str
    severity: str
    type: str
    is_read: Optional[bool] = False

class AlertCreate(AlertBase):
    pass

class AlertResponse(AlertBase):
    id: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True

# Family Profile Schemas
class FamilyProfileBase(BaseModel):
    name: str
    relationship: str
    age: int
    gender: str

class FamilyProfileCreate(FamilyProfileBase):
    pass

class FamilyProfileResponse(FamilyProfileBase):
    id: str
    primary_user_id: str
    created_at: datetime

    class Config:
        from_attributes = True

# Medication Schemas
class MedicationBase(BaseModel):
    profile_id: Optional[str] = None
    name: str
    dosage: str
    frequency: str
    time_of_intake: str

class MedicationCreate(MedicationBase):
    pass

class MedicationResponse(MedicationBase):
    id: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True

# Medical Report Schemas
class MedicalReportBase(BaseModel):
    profile_id: Optional[str] = None
    file_path: Optional[str] = None
    file_name: str
    extracted_data: Optional[Dict[str, Any]] = None
    abnormalities: Optional[List[str]] = None
    summary: Optional[str] = None

class MedicalReportCreate(MedicalReportBase):
    pass

class MedicalReportResponse(MedicalReportBase):
    id: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True
