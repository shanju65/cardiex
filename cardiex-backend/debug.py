import urllib.request
import json

reg_data = json.dumps({"name": "Test User", "email": "test99@example.com", "password": "password123"}).encode('utf-8')
req_reg = urllib.request.Request("http://localhost:8000/auth/register", data=reg_data, headers={'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(req_reg) as f:
        print("Register Success:", f.read().decode('utf-8'))
except urllib.error.HTTPError as e:
    print("Register Error:", e.code, e.read().decode('utf-8'))
