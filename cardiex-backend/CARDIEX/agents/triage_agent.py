from typing import Dict, Any, List

class TriageAgent:
    """
    Evaluates acute symptoms to determine emergency urgency.
    """
    
    # Simple predefined weights for symptoms
    SYMPTOM_WEIGHTS = {
        "chest pain": 10,
        "shortness of breath": 8,
        "arm pain": 6,
        "jaw pain": 6,
        "fainting": 7,
        "sweating": 5,
        "nausea": 4,
        "dizziness": 4,
        "irregular heartbeat": 5,
        "fatigue": 2,
        "headache": 2,
        "palpitations": 4
    }
    
    def analyze(self, symptoms: List[str], risk_context: str = "Low Risk") -> Dict[str, Any]:
        """
        Accepts symptom list and patient baseline risk.
        Returns: { urgency, confidence_score, message, action }
        """
        if not symptoms:
            return {
                "urgency": "Low",
                "confidence_score": 100,
                "message": "No symptoms reported.",
                "action": "Continue normal activities."
            }
            
        # 1. Base Scoring
        total_score = 0
        matched_symptoms = []
        for s in symptoms:
            s_lower = s.lower()
            match_found = False
            for key, weight in self.SYMPTOM_WEIGHTS.items():
                if key in s_lower:
                    total_score += weight
                    matched_symptoms.append(key)
                    match_found = True
                    break
            if not match_found:
                # Default weight for unknown symptoms to be safe
                total_score += 1
                
        # 2. Context Adjustment
        # High risk patients trigger emergencies more easily
        emergency_threshold = 10
        moderate_threshold = 5
        
        if risk_context.lower() in ["high risk", "high"]:
            emergency_threshold = 10
            moderate_threshold = 3
            
        # 3. Categorization
        confidence = min(80 + (len(matched_symptoms) * 5), 99) # Higher confidence if we recognize exact symptoms
        
        if total_score >= emergency_threshold or "chest pain" in matched_symptoms:
            return {
                "urgency": "Emergency",
                "confidence_score": confidence,
                "message": f"Critical symptoms detected '{', '.join(matched_symptoms)}' indicate a possible cardiac event.",
                "action": "Seek immediate medical help. Call emergency services."
            }
        elif total_score >= moderate_threshold:
            return {
                "urgency": "Moderate",
                "confidence_score": confidence,
                "message": "We detected concerning symptoms that require clinical evaluation.",
                "action": "Schedule an appointment with your doctor or utilize Telehealth consulting today."
            }
        else:
            return {
                "urgency": "Low",
                "confidence_score": confidence,
                "message": "Your symptoms appear to be low risk for acute cardiac events.",
                "action": "Rest and monitor. If symptoms worsen or persist, re-evaluate."
            }
