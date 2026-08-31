from typing import Dict, Any, List

class AnomalyAgent:
    """
    Analyzes historical health metric streams to detect adverse patterns.
    """
    
    def detect(self, health_logs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Accepts chronological health logs.
        Returns: List of { type: str, message: str, severity: str }
        """
        anomalies = []
        if not health_logs or len(health_logs) < 2:
            return []
            
        # Ensure logs are sorted chronologically
        logs = sorted(health_logs, key=lambda x: x.get('date', ''))
        
        # 1. Sustained Hypertension Check
        if len(logs) >= 3:
            recent_3 = logs[-3:]
            sustained_high = all(
                log.get('systolic_bp') is not None and log['systolic_bp'] > 140 
                for log in recent_3
            )
            if sustained_high:
                anomalies.append({
                    "type": "Sustained Hypertension",
                    "message": "Blood pressure has remained elevated (>140) for 3 consecutive readings.",
                    "severity": "High"
                })
                
        # 2. Fluid Retention (Heart Failure Context) Check
        if len(logs) >= 3:
            first_weight = logs[-3].get('weight')
            last_weight = logs[-1].get('weight')
            
            if first_weight and last_weight:
                diff = last_weight - first_weight
                if diff >= 2.0:
                    anomalies.append({
                        "type": "Fluid Retention Risk",
                        "message": f"Rapid weight gain detected (+{diff:.1f}kg). This may indicate fluid retention.",
                        "severity": "High"
                    })
                    
        # 3. Abnormal Heart Rate Spikes/Drops
        last_hr = logs[-1].get('heart_rate')
        if last_hr:
            if last_hr >= 100:
                anomalies.append({
                    "type": "Tachycardia Alert",
                    "message": f"Resting heart rate spike detected ({last_hr} bpm).",
                    "severity": "Moderate"
                })
            elif last_hr > 0 and last_hr < 50:
                anomalies.append({
                    "type": "Bradycardia Alert",
                    "message": f"Resting heart rate drop detected ({last_hr} bpm).",
                    "severity": "Moderate"
                })

        return anomalies
