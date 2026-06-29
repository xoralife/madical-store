#!/usr/bin/env python3
"""
Pharmacy Management System - Simple API Test
Tests all endpoints without Unicode issues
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
    headers = {}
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

        if "token" in result:
            TOKEN = result.get('access_token', '')

        return passed, result
    except Exception as e:
        print("[FAIL] %s - Exception: %s" % (name, str(e)))
        results.append((name, False))
        return False, {}

print("\n" + "="*70)
print("PHARMACY MANAGEMENT SYSTEM - API ENDPOINT TEST")
print("="*70 + "\n")

# AUTHENTICATION
print("\n--- AUTHENTICATION ENDPOINTS ---\n")
test("Register User", "POST", "/auth/register", {
    "username": "testuser",
    "email": "test@pharmacy.com",
    "password": "test123",
    "role": "cashier"
}, 201)

test("Login Admin", "POST", "/auth/login", {
    "email": "admin@pharmacy.com",
    "password": "admin123"
}, 200)

test("Get Current User", "GET", "/auth/me", expected_status=200)

# USER MANAGEMENT
print("\n--- USER MANAGEMENT ENDPOINTS ---\n")
test("List Users", "GET", "/users", expected_status=200)
test("Get User 1", "GET", "/users/1", expected_status=200)

# MEDICINES
print("\n--- MEDICINE ENDPOINTS ---\n")
test("Add Medicine", "POST", "/medicines", {
    "name": "TestMed",
    "description": "Test",
    "price": 9.99,
    "quantity": 50,
    "batch_number": "BATCH-001"
}, 201)

test("List Medicines", "GET", "/medicines", expected_status=200)
test("Get Medicine 1", "GET", "/medicines/1", expected_status=200)
test("Low Stock Medicines", "GET", "/medicines/low-stock/alert", expected_status=200)

# SALES
print("\n--- SALES ENDPOINTS ---\n")
test("Make Sale", "POST", "/sales", {
    "medicine_id": 1,
    "quantity_sold": 5
}, 201)

test("List All Sales", "GET", "/sales", expected_status=200)
test("My Sales", "GET", "/sales/my", expected_status=200)
test("Daily Report", "GET", "/sales/reports/daily", expected_status=200)
test("Monthly Report", "GET", "/sales/reports/monthly", expected_status=200)
test("By Medicine Report", "GET", "/sales/reports/by-medicine", expected_status=200)

# DASHBOARD
print("\n--- DASHBOARD ENDPOINTS ---\n")
test("Dashboard Stats", "GET", "/dashboard/stats", expected_status=200)
test("Low Stock Alerts", "GET", "/dashboard/low-stock", expected_status=200)
test("Sales Report", "GET", "/dashboard/sales-report", expected_status=200)
test("User Stats", "GET", "/dashboard/user-stats", expected_status=200)
test("Full Dashboard", "GET", "/dashboard/full", expected_status=200)

# ROOT
print("\n--- ROOT ENDPOINT ---\n")
test("Root", "GET", "/", expected_status=200)

# SUMMARY
print("\n" + "="*70)
passed_count = sum(1 for _, p in results if p)
total_count = len(results)
print("RESULTS: %d/%d tests passed" % (passed_count, total_count))
print("="*70 + "\n")

if passed_count == total_count:
    print("SUCCESS! All APIs are working correctly.")
else:
    print("FAILED! Some APIs need fixing:")
    for name, passed in results:
        if not passed:
            print("  - %s" % name)
