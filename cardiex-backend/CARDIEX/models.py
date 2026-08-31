import uuid
from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship as db_relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    full_name = Column(String)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    health_profile = db_relationship("HealthProfile", back_populates="user", uselist=False)
    risk_assessments = db_relationship("RiskAssessment", back_populates="user")
    daily_health_logs = db_relationship("DailyHealthLog", back_populates="user")
    symptom_logs = db_relationship("SymptomLog", back_populates="user")
    alerts = db_relationship("Alert", back_populates="user")
    family_profiles = db_relationship("FamilyProfile", back_populates="primary_user")
    medications = db_relationship("Medication", back_populates="user")
    medical_reports = db_relationship("MedicalReport", back_populates="user")

class FamilyProfile(Base):
    __tablename__ = "family_profiles"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    primary_user_id = Column(String, ForeignKey("users.id"))
    
    name = Column(String)
    relationship = Column(String)
    age = Column(Integer)
    gender = Column(String)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    primary_user = db_relationship("User", back_populates="family_profiles")
    health_profile = db_relationship("HealthProfile", back_populates="profile", uselist=False)
    risk_assessments = db_relationship("RiskAssessment", back_populates="profile")
    daily_health_logs = db_relationship("DailyHealthLog", back_populates="profile")
    symptom_logs = db_relationship("SymptomLog", back_populates="profile")
    alerts = db_relationship("Alert", back_populates="profile")
    medications = db_relationship("Medication", back_populates="profile")
    medical_reports = db_relationship("MedicalReport", back_populates="profile")

class HealthProfile(Base):
    __tablename__ = "health_profiles"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    profile_id = Column(String, ForeignKey("family_profiles.id"), nullable=True)
    
    age = Column(Integer)
    gender = Column(String) # "Male", "Female", "Other"
    height = Column(Float) # in cm
    weight = Column(Float) # in kg
    bmi = Column(Float)
    
    systolic_bp = Column(Integer)
    diastolic_bp = Column(Integer)
    cholesterol = Column(Integer)
    
    smoker = Column(Boolean, default=False)
    diabetes = Column(Boolean, default=False)
    family_history = Column(Boolean, default=False)
    physical_activity_level = Column(String) # "low", "medium", "high"
    current_medications = Column(String, nullable=True)
    resting_heart_rate = Column(Integer, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = db_relationship("User", back_populates="health_profile")
    profile = db_relationship("FamilyProfile", back_populates="health_profile")

class RiskAssessment(Base):
    __tablename__ = "risk_assessments"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    profile_id = Column(String, ForeignKey("family_profiles.id"), nullable=True)
    
    risk_score = Column(Integer)
    risk_level = Column(String) # "Low", "Moderate", "High", "Critical"
    explanation = Column(JSON) # List of strings explaining the risk
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = db_relationship("User", back_populates="risk_assessments")
    profile = db_relationship("FamilyProfile", back_populates="risk_assessments")

class DailyHealthLog(Base):
    __tablename__ = "daily_health_logs"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    profile_id = Column(String, ForeignKey("family_profiles.id"), nullable=True)
    
    systolic_bp = Column(Integer, nullable=True)
    diastolic_bp = Column(Integer, nullable=True)
    heart_rate = Column(Integer, nullable=True)
    weight = Column(Float, nullable=True)
    
    logged_at = Column(DateTime, default=datetime.utcnow)

    user = db_relationship("User", back_populates="daily_health_logs")
    profile = db_relationship("FamilyProfile", back_populates="daily_health_logs")


class SymptomLog(Base):
    __tablename__ = "symptom_logs"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    profile_id = Column(String, ForeignKey("family_profiles.id"), nullable=True)
    
    symptoms = Column(JSON) # List of reported symptoms
    severity = Column(String) # "Low", "Moderate", "Emergency"
    
    logged_at = Column(DateTime, default=datetime.utcnow)

    user = db_relationship("User", back_populates="symptom_logs")
    profile = db_relationship("FamilyProfile", back_populates="symptom_logs")

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    profile_id = Column(String, ForeignKey("family_profiles.id"), nullable=True)
    
    message = Column(String)
    severity = Column(String) # "Low", "Moderate", "High", "Critical"
    type = Column(String) # e.g. "Sustained Hypertension", "Tachycardia"
    is_read = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = db_relationship("User", back_populates="alerts")
    profile = db_relationship("FamilyProfile", back_populates="alerts")

class Medication(Base):
    __tablename__ = "medications"
    
    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    profile_id = Column(String, ForeignKey("family_profiles.id"), nullable=True)
    
    name = Column(String)
    dosage = Column(String)
    frequency = Column(String)
    time_of_intake = Column(String)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = db_relationship("User", back_populates="medications")
    profile = db_relationship("FamilyProfile", back_populates="medications")

class MedicalReport(Base):
    __tablename__ = "medical_reports"
    
    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    profile_id = Column(String, ForeignKey("family_profiles.id"), nullable=True)
    
    file_path = Column(String, nullable=True)
    file_name = Column(String)
    extracted_data = Column(JSON, nullable=True)
    abnormalities = Column(JSON, nullable=True)
    summary = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = db_relationship("User", back_populates="medical_reports")
    profile = db_relationship("FamilyProfile", back_populates="medical_reports")
