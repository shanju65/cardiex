from typing import List, Dict, Any
from schemas import HealthProfileBase

def calculate_risk_score(profile: HealthProfileBase) -> Dict[str, Any]:
    score = 0
    explanation = []

    # Age Rule
    if profile.age > 50:
        score += 2
        explanation.append("Age > 50 adds +2 risk points.")
    
    # Systolic BP Rule
    if profile.systolic_bp > 140:
        score += 3
        explanation.append("Systolic BP > 140 adds +3 risk points.")
    
    # Cholesterol Rule
    if profile.cholesterol > 240:
        score += 2
        explanation.append("Cholesterol > 240 adds +2 risk points.")
    
    # Smoker Rule
    if profile.smoker:
        score += 2
        explanation.append("Smoking adds +2 risk points.")
    
    # Diabetes Rule
    if profile.diabetes:
        score += 3
        explanation.append("Diabetes adds +3 risk points.")
    
    # Family History Rule
    if profile.family_history:
        score += 2
        explanation.append("Family history of heart disease adds +2 risk points.")
    
    # Physical Activity Rule
    if profile.physical_activity_level.lower() == "low":
        score += 1
        explanation.append("Low physical activity adds +1 risk points.")
    
    # Risk Level Mapping
    if score <= 2:
        risk_level = "Low"
    elif score <= 5:
        risk_level = "Moderate"
    elif score <= 8:
        risk_level = "High"
    else:
        risk_level = "Critical"

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "explanation": explanation
    }
