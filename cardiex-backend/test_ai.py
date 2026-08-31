import urllib.request
import json
import os

token = ""

def get_token():
    import urllib.parse
    import urllib.request
    import json
    
    # Register first since DB was dropped
    reg_data = json.dumps({"name": "Test User", "email": "test@example.com", "password": "password123"}).encode('utf-8')
    req_reg = urllib.request.Request("http://localhost:8000/auth/register", data=reg_data, headers={'Content-Type': 'application/json'})
    try:
        urllib.request.urlopen(req_reg)
    except Exception as e:
        print("Registration (may already exist):", e)

    data = urllib.parse.urlencode({"username": "test@example.com", "password": "password123"}).encode("utf-8")
    req = urllib.request.Request("http://localhost:8000/auth/login", data=data)
    
    try:
        with urllib.request.urlopen(req) as f:
            res = json.loads(f.read().decode('utf-8'))
            return res.get("access_token")
    except Exception as e:
        print("Login err:", e)
        return None

def chat(token, msg):
    data = json.dumps({"message": msg}).encode('utf-8')
    req = urllib.request.Request("http://localhost:8000/ai/chat", data=data, headers={
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {token}'
    })
    try:
        with urllib.request.urlopen(req) as f:
            res = json.loads(f.read().decode('utf-8'))
            print(f"--- Query: {msg} ---")
            print(f"Answer: {res['answer']}\nSources: {res['sources']}\nWarnings: {res['warnings']}\n")
    except urllib.error.HTTPError as e:
        print("Chat Error:", e.code, e.read().decode('utf-8'))

if __name__ == "__main__":
    t = get_token()
    if t:
        chat(t, "Hello, can you explain what blood pressure is?")
        chat(t, "I am having severe chest pain right now.")
    else:
        print("Could not get token.")
