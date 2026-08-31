from typing import Dict, Any, List

class RiskAgent:
    """
    Evaluates cardiovascular risk based on patient clinicals.
    """
    
    def assess(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        Accepts structured health profile input.
        Returns: { risk_score, risk_category, factors, explanation }
        """
        score = 0
        factors = []
        
        # 1. Age Factor
        age = profile.get("age", 0)
        if age > 50:
            score += 2
            factors.append("Age > 50")
        if age > 65:
            score += 3
            factors.append("Age > 65")
            
        # 2. Blood Pressure Factor
        sys_bp = profile.get("systolic_bp", 120)
        dia_bp = profile.get("diastolic_bp", 80)
        if sys_bp > 140 or dia_bp > 90:
            score += 3
            factors.append(f"High BP ({sys_bp}/{dia_bp})")
        elif sys_bp > 130 or dia_bp > 85:
            score += 1
            factors.append(f"Elevated BP ({sys_bp}/{dia_bp})")
            
        # 3. Cholesterol Factor
        cholesterol = profile.get("cholesterol", 150)
        if cholesterol > 240:
            score += 3
            factors.append(f"High Cholesterol ({cholesterol})")
        elif cholesterol > 200:
            score += 1
            factors.append("Borderline High Cholesterol")
            
        # 4. Lifestyle Factors
        if profile.get("smoker"):
            score += 4
            factors.append("Smoking")
        if profile.get("diabetes"):
            score += 4
            factors.append("Diabetes")
            
        # 5. BMI Factor
        weight = profile.get("weight", 0)
        height = profile.get("height", 1)  # avoid division by zero
        bmi = weight / ((height / 100) ** 2) if height > 0 else 0
        
        if bmi >= 30:
            score += 2
            factors.append(f"Obesity (BMI {bmi:.1f})")
            
        # Category Logic
        category = "Low Risk"
        explanation = "Your cardiac risk is currently low based on the provided metrics."
        
        if score >= 10:
            category = "High Risk"
            explanation = "Your risk is High due to significant contributing factors."
        elif score >= 5:
            category = "Moderate Risk"
            explanation = "Your risk is Moderate. Lifestyle changes are recommended."
            
        return {
            "risk_score": score,
            "risk_category": category,
            "factors": factors,
            "explanation": explanation
        }
