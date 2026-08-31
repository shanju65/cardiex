from typing import List, Dict, Any
from schemas import HealthProfileBase

def calculate_risk_score(profile: HealthProfileBase) -> Dict[str, Any]:
    score = 0
    recommendations = []

    # Age Rule
    if profile.age > 50:
        score += 2
    
    # Systolic BP Rule
    if profile.systolic_bp > 140:
        score += 3
        recommendations.append("Monitor blood pressure")
    
    # Cholesterol Rule
    if profile.cholesterol > 240:
        score += 2
        recommendations.append("Reduce cholesterol")
    
    # Smoker Rule
    if profile.smoker:
        score += 2
        recommendations.append("Quit smoking")
    
    # Diabetes Rule
    if profile.diabetes:
        score += 3
        recommendations.append("Manage diabetes")
    
    # Family History Rule
    if profile.family_history:
        score += 2
    
    # Physical Activity Rule
    if profile.physical_activity.lower() == "low":
        score += 1
        recommendations.append("Increase physical activity")
    
    # Risk Category Mapping
    if score <= 2:
        risk_category = "Low Risk"
    elif score <= 5:
        risk_category = "Medium Risk"
        recommendations.append("Consult a cardiologist")
    elif score <= 8:
        risk_category = "High Risk"
        recommendations.append("Consult a cardiologist")
    else:
        risk_category = "Critical Risk"
        recommendations.append("Consult a cardiologist immediately")

    # Filter out duplicate recommendations if any (though simple rules don't produce dupes)
    # Ensure there's a fallback if no specific issue is found
    if not recommendations:
        recommendations.append("Continue current healthy lifestyle")

    return {
        "risk_score": score,
        "risk_category": risk_category,
        "recommendations": recommendations
    }
