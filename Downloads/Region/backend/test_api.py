import urllib.request
import json

# Login first
login_data = json.dumps({"email": "test@example.com", "password": "password123"}).encode()
login_req = urllib.request.Request('http://localhost:5000/api/auth/login',
    data=login_data,
    headers={"Content-Type": "application/json"},
    method='POST'
)
login_response = urllib.request.urlopen(login_req)
login_json = json.loads(login_response.read())
token = login_json['access_token']
print("Token:", token[:50] + "...")

# Try to add person
data = {
    "employee_id": "EMP456",
    "display_name": "Jane Smith", 
    "region": "NAO",
    "manager_id": "MGR456",
    "team": "Frontend"
}
print("\nSending to /api/persons with data:", data)

data_json = json.dumps(data).encode()
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

req = urllib.request.Request('http://localhost:5000/api/persons',
    data=data_json,
    headers=headers,
    method='POST'
)

try:
    response = urllib.request.urlopen(req)
    print("Response status:", response.status)
    print("Response body:", response.read().decode())
except urllib.error.HTTPError as e:
    print("Response status:", e.code)
    print("Response body:", e.read().decode())
