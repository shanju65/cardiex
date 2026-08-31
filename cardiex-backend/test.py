import urllib.request
import json

data = json.dumps({"name": "Test User", "email": "test@example.com", "password": "password123"}).encode('utf-8')
req = urllib.request.Request("http://localhost:8000/auth/register", data=data, headers={'Content-Type': 'application/json'})

try:
    with urllib.request.urlopen(req) as f:
        print("Status Code:", f.status)
        print("Response:", f.read().decode('utf-8'))
except urllib.error.HTTPError as e:
    print("Status Code:", e.code)
    print("Response:", e.read().decode('utf-8'))
except Exception as e:
    print("Error:", e)
