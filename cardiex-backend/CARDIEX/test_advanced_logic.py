import requests
import uuid

BASE_URL = "http://localhost:8001"

def run_tests():
    print("Testing Advanced Logic Endpoints...")
    email = f"adv_test_{uuid.uuid4()}@example.com"
    requests.post(f"{BASE_URL}/auth/register", json={"full_name": "Adv Test User", "email": email, "password": "password123"})
    res = requests.post(f"{BASE_URL}/auth/login", data={"username": email, "password": "password123"})
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Send 3 identical High BP logs to trigger Sustained Hypertension
    for _ in range(3):
        requests.post(f"{BASE_URL}/daily/health", json={"systolic_bp": 145, "diastolic_bp": 95, "heart_rate": 105, "weight": 70.0}, headers=headers)
        
    print("Testing Anomalies (Sustained HTN and Tachycardia)...")
    res = requests.get(f"{BASE_URL}/intelligence/anomalies", headers=headers)
    alerts = res.json()["insights_and_alerts"]
    print("Alerts:", alerts)
    assert any("Sustained Hypertension" in a for a in alerts), "Failed to detect Hypertension"
    assert any("Tachycardia" in a for a in alerts), "Failed to detect Tachycardia"
    print("Advanced Intelligence OK")
    
    # Test Advanced Triage Scoring
    print("Testing Advanced Triage (Multiple Moderate symptoms)...")
    res = requests.post(f"{BASE_URL}/daily/symptoms", json={"symptoms": ["dizziness", "palpitations", "fatigue"]}, headers=headers)
    # Check severity (4 + 4 + 2 = 10 -> Emergency)
    assert res.json()["severity"] == "Emergency", f"Expected Emergency, got {res.json()['severity']}"
    print("Advanced Triage OK")
    
    print("\nALL ADVANCED LOGIC TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    run_tests()
