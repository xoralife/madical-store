#!/usr/bin/env python3
"""
Pharmacy Management System - Complete API Test
Properly handles JWT token for authenticated endpoints
"""

import requests
import json

BASE_URL = "http://localhost:8000"
TOKEN = None
results = []

def test(name, method, endpoint, data=None, expected_status=200):
    """Test a single endpoint"""
    global TOKEN
    url = f"{BASE_URL}{endpoint}"
    headers = {'Content-Type': 'application/json'}
    if TOKEN:
        headers['Authorization'] = f"Bearer {TOKEN}"

    try:
        if method == "GET":
            response = requests.get(url, headers=headers)
        elif method == "POST":
            response = requests.post(url, json=data, headers=headers)
        elif method == "PUT":
            response = requests.put(url, json=data, headers=headers)
        elif method == "DELETE":
            response = requests.delete(url, headers=headers)

        passed = response.status_code == expected_status
        result = response.json() if response.text else {}

        status = "PASS" if passed else "FAIL"
        print("[%s] %s - Status: %d" % (status, name, response.status_code))

        if not passed:
            print("  Error: %s" % result)

        results.append((name, passed))

        # Extract token from login response
        if endpoint == "/auth/login" and "access_token" in result:
            TOKEN = result['access_token']
            print("  Token extracted: %s..." % TOKEN[:20])

        return passed, result
    except Exception as e:
        print("[FAIL] %s - Exception: %s" % (name, str(e)))
        results.append((name, False))
        return False, {}

print("\n" + "="*70)
print("PHARMACY MANAGEMENT SYSTEM - COMPLETE API TEST")
print("="*70 + "\n")

# AUTHENTICATION
print("\n--- AUTHENTICATION ENDPOINTS ---\n")
test("1. Login Admin", "POST", "/auth/login", {
    "email": "admin@pharmacy.com",
    "password": "admin123"
}, 200)

test("2. Get Current User", "GET", "/auth/me", expected_status=200)

# USER MANAGEMENT
print("\n--- USER MANAGEMENT ENDPOINTS ---\n")
test("3. List Users", "GET", "/users", expected_status=200)
test("4. Get User 1", "GET", "/users/1", expected_status=200)

# MEDICINES
print("\n--- MEDICINE ENDPOINTS ---\n")
test("5. Add Medicine", "POST", "/medicines", {
    "name": "Aspirin",
    "description": "Pain reliever",
    "price": 9.99,
    "quantity": 100,
    "batch_number": "BATCH-001"
}, 201)

test("6. List Medicines", "GET", "/medicines", expected_status=200)
test("7. Get Medicine 1", "GET", "/medicines/1", expected_status=200)
test("8. Low Stock Medicines", "GET", "/medicines/low-stock/alert", expected_status=200)

# SALES
print("\n--- SALES ENDPOINTS ---\n")
test("9. Make Sale", "POST", "/sales", {
    "medicine_id": 1,
    "quantity_sold": 5
}, 201)

test("10. List All Sales", "GET", "/sales", expected_status=200)
test("11. My Sales", "GET", "/sales/my", expected_status=200)
test("12. Daily Report", "GET", "/sales/reports/daily", expected_status=200)
test("13. Monthly Report", "GET", "/sales/reports/monthly", expected_status=200)
test("14. By Medicine Report", "GET", "/sales/reports/by-medicine", expected_status=200)

# DASHBOARD
print("\n--- DASHBOARD ENDPOINTS ---\n")
test("15. Dashboard Stats", "GET", "/dashboard/stats", expected_status=200)
test("16. Low Stock Alerts", "GET", "/dashboard/low-stock", expected_status=200)
test("17. Sales Report", "GET", "/dashboard/sales-report", expected_status=200)
test("18. User Stats", "GET", "/dashboard/user-stats", expected_status=200)
test("19. Full Dashboard", "GET", "/dashboard/full", expected_status=200)

# ROOT
print("\n--- ROOT ENDPOINT ---\n")
test("20. Root Endpoint", "GET", "/", expected_status=200)

# SUMMARY
print("\n" + "="*70)
passed_count = sum(1 for _, p in results if p)
total_count = len(results)
print("RESULTS: %d/%d tests PASSED" % (passed_count, total_count))
print("="*70 + "\n")

if passed_count == total_count:
    print("SUCCESS! All %d APIs are working correctly." % total_count)
    print("\nBackend API Status: FULLY OPERATIONAL")
    print("Ready to move to frontend development!")
else:
    print("WARNING! %d API(s) need fixing:" % (total_count - passed_count))
    for i, (name, passed) in enumerate(results, 1):
        if not passed:
            print("  %d. %s" % (i, name))
