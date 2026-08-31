import uuid
from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    health_profiles = relationship("HealthProfile", back_populates="user")
    risk_assessments = relationship("RiskAssessment", back_populates="user")
    symptom_logs = relationship("SymptomLog", back_populates="user")
    medications = relationship("Medication", back_populates="user", cascade="all, delete-orphan")
    health_metrics = relationship("HealthMetric", back_populates="user", cascade="all, delete-orphan")
    alerts = relationship("Alert", back_populates="user", cascade="all, delete-orphan")
    family_members = relationship("FamilyMember", back_populates="owner", cascade="all, delete-orphan")

class HealthProfile(Base):
    __tablename__ = "health_profiles"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    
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
    physical_activity = Column(String) # "low", "medium", "high"
    resting_heart_rate = Column(Integer)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="health_profiles")

class RiskAssessment(Base):
    __tablename__ = "risk_assessments"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    
    risk_score = Column(Integer)
    risk_category = Column(String) # "Low", "Medium", "High", "Critical"
    recommendations = Column(JSON) # List of strings explaining the medical advice
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="risk_assessments")

class SymptomLog(Base):
    __tablename__ = "symptom_logs"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    
    symptoms_reported = Column(JSON) # List of exact symptoms
    urgency_level = Column(String) # "Low", "Moderate", "High", "Emergency"
    analysis_result = Column(JSON) # e.g. {"message": "...", "recommendation": "..."}
    
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="symptom_logs")

class Medication(Base):
    __tablename__ = "medications"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    name = Column(String, index=True)
    dosage = Column(String)
    frequency = Column(String)
    start_date = Column(DateTime)
    end_date = Column(DateTime, nullable=True)
    reminder_time = Column(String, nullable=True) # e.g. "08:00 AM"
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="medications")

class HealthMetric(Base):
    __tablename__ = "health_metrics"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    metric_type = Column(String, index=True)
    value = Column(String)
    unit = Column(String)
    recorded_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="health_metrics")

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    alert_type = Column(String, index=True)
    message = Column(String)
    severity = Column(String)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="alerts")

class FamilyMember(Base):
    __tablename__ = "family_members"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    owner_user_id = Column(String, ForeignKey("users.id"))
    name = Column(String)
    age = Column(Integer)
    relationship_type = Column(String)
    health_profile_id = Column(String, ForeignKey("health_profiles.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="family_members")
    health_profile = relationship("HealthProfile")
