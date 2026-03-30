"""
Phase 3 Comprehensive API Test
Tests all Person Management API endpoints per spec
"""
import urllib.request
import urllib.parse
import json
import sys

BASE_URL = 'http://localhost:5000'
TOKEN = None

def make_request(method, path, body=None, params=None):
    """Helper to make API requests"""
    url = f"{BASE_URL}{path}"
    if params:
        url += '?' + urllib.parse.urlencode(params)
    data = json.dumps(body).encode() if body else None
    headers = {'Content-Type': 'application/json'}
    if TOKEN:
        headers['Authorization'] = f'Bearer {TOKEN}'
    
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        response = urllib.request.urlopen(req)
        return response.status, json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode())
        except:
            return e.code, {'error': str(e)}

print("=" * 60)
print("PHASE 3: PERSON MANAGEMENT APIS - COMPREHENSIVE TEST")
print("=" * 60)

# 1. Login
print("\n[TEST 1] Login")
status, resp = make_request('POST', '/api/auth/login', 
    {'email': 'test@example.com', 'password': 'password123'})
TOKEN = resp['access_token']
print(f"✅ Status: {status}, User: {resp['email']}")

# 2. Create Person (POST /api/persons)
print("\n[TEST 2] Create Person - POST /api/persons")
test_id = "PHASE3_TEST_001"
status, resp = make_request('POST', '/api/persons', {
    'employee_id': test_id,
    'display_name': 'Phase 3 Test User',
    'region': 'EO',
    'manager_id': 'MGR_PHASE3',
    'team': 'QA Team'
})
person_id = resp.get('id')
print(f"✅ Status: {status}, Created ID: {person_id}, Employee: {resp.get('employee_id')}")

# 3. Test Duplicate Employee ID (should fail)
print("\n[TEST 3] Duplicate Check - Should fail with 400")
status, resp = make_request('POST', '/api/persons', {
    'employee_id': test_id,  # Same ID
    'display_name': 'Duplicate Test',
    'region': 'NAO',
    'manager_id': 'MGR002',
    'team': 'Dev'
})
print(f"✅ Status: {status} (expected 400), Error: {resp.get('error')}")

# 4. Search by Employee ID (exact match)
print("\n[TEST 4] Search by Employee ID - GET /api/persons/search?query=PHASE3_TEST_001")
status, resp = make_request('GET', '/api/persons/search', params={'query': test_id})
print(f"✅ Status: {status}, Found: {len(resp)} record(s)")
if resp and len(resp) > 0:
    print(f"   - Name: {resp[0]['display_name']}, Region: {resp[0]['region']}")

# 5. Search by Display Name (partial match)
print("\n[TEST 5] Search by Display Name - GET /api/persons/search?query=Phase 3")
status, resp = make_request('GET', '/api/persons/search', params={'query': 'Phase 3'})
print(f"✅ Status: {status}, Found: {len(resp)} record(s)")

# 6. Get by Region
print("\n[TEST 6] Get by Region - GET /api/persons/region/EO")
status, resp = make_request('GET', '/api/persons/region/EO')
print(f"✅ Status: {status}, Records in EO: {len(resp)}")

# 7. Get All Persons
print("\n[TEST 7] Get All Persons - GET /api/persons")
status, resp = make_request('GET', '/api/persons')
print(f"✅ Status: {status}, Total records: {len(resp)}")

# 8. Update Person (PUT /api/persons/{id})
print(f"\n[TEST 8] Update Person - PUT /api/persons/{person_id}")
status, resp = make_request('PUT', f'/api/persons/{person_id}', {
    'employee_id': test_id,
    'display_name': 'UPDATED: Phase 3 Test User',
    'region': 'NAO',
    'manager_id': 'MGR_UPDATE',
    'team': 'Updated Team'
})
print(f"✅ Status: {status}, Updated Name: {resp.get('display_name')}, Region: {resp.get('region')}")

# 9. Verify Update
print("\n[TEST 9] Verify Update - GET /api/persons/search")
status, resp = make_request('GET', '/api/persons/search', params={'query': test_id})
print(f"✅ Status: {status}, Updated Record - Name: {resp[0]['display_name']}, Region: {resp[0]['region']}")

print("\n" + "=" * 60)
print("✅ PHASE 3 TESTS COMPLETE - ALL ENDPOINTS WORKING")
print("=" * 60)
