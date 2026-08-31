from typing import List, Dict, Any

def analyze_symptoms(symptoms: List[str]) -> Dict[str, Any]:
    # Normalize inputs
    symptoms = [s.lower() for s in symptoms]
    
    # Emergency Keywords
    emergency_symptoms = ["chest pain", "shortness of breath", "fainting"]
    high_risk_symptoms = ["sweating", "arm pain", "jaw pain", "irregular heartbeat"]
    moderate_symptoms = ["dizziness", "nausea", "fatigue"]
    
    # Count occurrences
    emergency_count = sum(1 for s in symptoms if s in emergency_symptoms)
    high_risk_count = sum(1 for s in symptoms if s in high_risk_symptoms)
    moderate_count = sum(1 for s in symptoms if s in moderate_symptoms)
    
    urgency_level = "Low"
    message = "Your reported symptoms do not currently indicate a severe cardiac event."
    recommendation = "Monitor symptoms and rest."

    # Triage Logic Rules
    if emergency_count >= 1 and (high_risk_count >= 1 or emergency_count >= 2):
        urgency_level = "Emergency"
        message = "Critical combination of cardiac symptoms detected."
        recommendation = "Call emergency services immediately."
    elif emergency_count == 1:
        urgency_level = "High"
        message = "You are experiencing a primary cardiac warning sign."
        recommendation = "Seek immediate medical attention."
    elif high_risk_count >= 2:
        urgency_level = "High"
        message = "Multiple elevated risk symptoms detected."
        recommendation = "Seek immediate medical attention."
    elif high_risk_count == 1 or moderate_count >= 2:
        urgency_level = "Moderate"
        message = "You are experiencing symptoms that require evaluation."
        recommendation = "Consult a doctor soon."

    return {
        "urgency_level": urgency_level,
        "message": message,
        "recommendation": recommendation
    }
