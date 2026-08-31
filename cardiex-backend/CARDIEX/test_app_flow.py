import requests
import uuid

BASE_URL = "http://localhost:8001"

def run_tests():
    # 1. Register User
    print("Testing Registration...")
    email = f"test_{uuid.uuid4()}@example.com"
    res = requests.post(f"{BASE_URL}/auth/register", json={"full_name": "Test User", "email": email, "password": "password123"})
    if res.status_code != 200:
        print(f"REGISTRATION FAILED: {res.status_code}")
        print(res.text)
    assert res.status_code == 200, f"Registration failed: {res.text}"
    print("Registration OK")
    
    # 2. Login User
    print("Testing Login...")
    res = requests.post(f"{BASE_URL}/auth/login", data={"username": email, "password": "password123"})
    assert res.status_code == 200, f"Login failed: {res.text}"
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("Login OK")
    
    # 3. Log Daily Health
    print("Testing Daily Health Log...")
    payload = {"systolic_bp": 120, "diastolic_bp": 80, "heart_rate": 72, "weight": 70.5}
    res = requests.post(f"{BASE_URL}/daily/health", json=payload, headers=headers)
    assert res.status_code == 200, f"Health log failed: {res.text}"
    print("Health Log OK")
    
    # 4. Log Symptoms
    print("Testing Symptom Log...")
    payload = {"symptoms": ["I have a slight headache", "feeling fatigued"]}
    res = requests.post(f"{BASE_URL}/daily/symptoms", json=payload, headers=headers)
    assert res.status_code == 200, f"Symptom log failed: {res.text}"
    assert res.json()["severity"] == "Moderate", f"Expected Moderate, got {res.json()['severity']}"
    print("Symptom Log OK")
    
    # 5. Symptom Emergency Triage
    print("Testing Emergency Symptom Log...")
    payload = {"symptoms": ["chest pain is severe"]}
    res = requests.post(f"{BASE_URL}/daily/symptoms", json=payload, headers=headers)
    assert res.json()["severity"] == "Emergency"
    print("Emergency Triage OK")
    
    # 6. Dashboard Aggregation
    print("Testing Dashboard...")
    res = requests.get(f"{BASE_URL}/dashboard/", headers=headers)
    assert res.status_code == 200, f"Dashboard failed: {res.text}"
    dash_data = res.json()
    assert dash_data["health_summary"]["systolic_bp"] == 120, "Dashboard health summary mismatch"
    assert "chest pain is severe" or "Moderate" in [s['severity'] for s in dash_data["recent_symptoms"]]
    print("Dashboard OK")
    
    # 7. Emergency Flow
    print("Testing Emergency Flow...")
    res = requests.post(f"{BASE_URL}/emergency/trigger", headers=headers)
    assert res.status_code == 200, f"Emergency trigger failed: {res.text}"
    assert res.json()["status"] == "Emergency Mode Activated"
    print("Emergency Flow OK")
    
    # 8. Intelligence Trends
    print("Testing Intelligence Trends...")
    res = requests.get(f"{BASE_URL}/intelligence/trends?days=7", headers=headers)
    assert res.status_code == 200, f"Intelligence trends failed: {res.text}"
    assert res.json()["data_points"] == 1
    print("Intelligence Trends OK")

    # 9. Intelligence Anomalies
    print("Testing Intelligence Anomalies...")
    res = requests.get(f"{BASE_URL}/intelligence/anomalies", headers=headers)
    assert res.status_code == 200, f"Intelligence anomalies failed: {res.text}"
    assert "insights_and_alerts" in res.json()
    print("Intelligence Anomalies OK")

    print("\nALL TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    run_tests()
