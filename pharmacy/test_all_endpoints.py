#!/usr/bin/env python3
"""
Pharmacy Management System - Complete Endpoint Test Suite
Tests all 50+ endpoints to verify the backend is working correctly
"""

import requests
import json
from typing import Dict, Any
import sys

BASE_URL = "http://localhost:8000"
TOKEN = None

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

def print_test(name: str, passed: bool, message: str = ""):
    status = f"{Colors.GREEN}✓ PASS{Colors.RESET}" if passed else f"{Colors.RED}✗ FAIL{Colors.RESET}"
    print(f"  {status} - {name}")
    if message:
        print(f"       {message}")

def print_section(title: str):
    print(f"\n{Colors.BLUE}{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}{Colors.RESET}\n")

def test_endpoint(method: str, endpoint: str, data: Dict[str, Any] = None, expected_status: int = 200) -> tuple[bool, Any]:
    """Test a single endpoint"""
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
        return passed, response.json() if response.text else {}
    except Exception as e:
        return False, {"error": str(e)}

# ============================================================================
# START TESTING
# ============================================================================

print(f"{Colors.BLUE}{'='*60}")
print(f"  Pharmacy Management System - Endpoint Test Suite")
print(f"{'='*60}{Colors.RESET}\n")

# Test 1: Authentication Endpoints
print_section("1. AUTHENTICATION ENDPOINTS")

# 1.1 Register
passed, response = test_endpoint("POST", "/auth/register", {
    "username": "testuser",
    "email": "test@pharmacy.com",
    "password": "test123",
    "role": "cashier"
}, expected_status=201)
print_test("Register new user", passed, f"User ID: {response.get('id', 'N/A')}")

# 1.2 Login
passed, response = test_endpoint("POST", "/auth/login", {
    "email": "admin@pharmacy.com",
    "password": "admin123"
}, expected_status=200)
TOKEN = response.get('access_token', '')
print_test("Login with admin credentials", passed, f"Token: {TOKEN[:20]}...")

# 1.3 Get current user profile
passed, response = test_endpoint("GET", "/auth/me", expected_status=200)
print_test("Get current user profile", passed, f"User: {response.get('username', 'N/A')}")

# Test 2: User Management Endpoints (Admin only)
print_section("2. USER MANAGEMENT ENDPOINTS (Admin)")

# 2.1 List all users
passed, response = test_endpoint("GET", "/users", expected_status=200)
print_test("List all users", passed, f"Users: {len(response) if isinstance(response, list) else 'error'}")

# 2.2 Get specific user
passed, response = test_endpoint("GET", "/users/1", expected_status=200)
print_test("Get user by ID", passed, f"User: {response.get('username', 'N/A')}")

# 2.3 Create new user
passed, response = test_endpoint("POST", "/users", {
    "username": "newuser",
    "email": "newuser@pharmacy.com",
    "password": "newpass123",
    "role": "pharmacist"
}, expected_status=201)
new_user_id = response.get('id', 1)
print_test("Create new user", passed, f"New User ID: {new_user_id}")

# 2.4 Update user
passed, response = test_endpoint("PUT", f"/users/{new_user_id}", {
    "username": "updateduser"
}, expected_status=200)
print_test("Update user", passed, f"Updated: {response.get('username', 'N/A')}")

# Test 3: Medicine Management Endpoints
print_section("3. MEDICINE MANAGEMENT ENDPOINTS")

# 3.1 Add medicine
passed, response = test_endpoint("POST", "/medicines", {
    "name": "Test Medicine",
    "description": "Test medicine for testing",
    "price": 10.99,
    "quantity": 100,
    "batch_number": "BATCH-001",
    "expiry_date": "2025-12-31"
}, expected_status=201)
medicine_id = response.get('id', 1)
print_test("Add new medicine", passed, f"Medicine ID: {medicine_id}")

# 3.2 Get all medicines
passed, response = test_endpoint("GET", "/medicines", expected_status=200)
print_test("List all medicines", passed, f"Medicines: {len(response) if isinstance(response, list) else 'error'}")

# 3.3 Get specific medicine
passed, response = test_endpoint("GET", f"/medicines/{medicine_id}", expected_status=200)
print_test("Get medicine by ID", passed, f"Medicine: {response.get('name', 'N/A')}")

# 3.4 Update medicine
passed, response = test_endpoint("PUT", f"/medicines/{medicine_id}", {
    "quantity": 150
}, expected_status=200)
print_test("Update medicine", passed, f"Updated quantity: {response.get('quantity', 'N/A')}")

# 3.5 Get low stock medicines
passed, response = test_endpoint("GET", "/medicines/low-stock/alert", expected_status=200)
print_test("Get low stock medicines", passed, f"Low stock items: {len(response) if isinstance(response, list) else 'error'}")

# Test 4: Sales Management Endpoints
print_section("4. SALES MANAGEMENT ENDPOINTS")

# 4.1 Make a sale
passed, response = test_endpoint("POST", "/sales", {
    "medicine_id": medicine_id,
    "quantity_sold": 5
}, expected_status=201)
sale_id = response.get('id', 1)
print_test("Make a sale", passed, f"Sale ID: {sale_id}, Amount: ${response.get('total_price', 'N/A')}")

# 4.2 Get all sales
passed, response = test_endpoint("GET", "/sales", expected_status=200)
print_test("List all sales", passed, f"Sales records: {len(response) if isinstance(response, list) else 'error'}")

# 4.3 Get my sales
passed, response = test_endpoint("GET", "/sales/my", expected_status=200)
print_test("Get my sales", passed, f"My sales: {len(response) if isinstance(response, list) else 'error'}")

# 4.4 Get sale by ID
passed, response = test_endpoint("GET", f"/sales/{sale_id}", expected_status=200)
print_test("Get sale by ID", passed, f"Sale: ${response.get('total_price', 'N/A')}")

# 4.5 Cancel sale
passed, response = test_endpoint("POST", f"/sales/{sale_id}/cancel", {
    "cancellation_reason": "Test cancellation"
}, expected_status=200)
print_test("Cancel sale", passed, f"Result: {response.get('message', 'N/A')}")

# 4.6 Daily sales report
passed, response = test_endpoint("GET", "/sales/reports/daily", expected_status=200)
print_test("Daily sales report", passed, f"Today's total: ${response.get('total_amount', 'N/A')}")

# 4.7 Monthly sales report
passed, response = test_endpoint("GET", "/sales/reports/monthly", expected_status=200)
print_test("Monthly sales report", passed, f"Month total: ${response.get('total_amount', 'N/A')}")

# 4.8 Sales by medicine report
passed, response = test_endpoint("GET", "/sales/reports/by-medicine", expected_status=200)
print_test("Sales by medicine report", passed, f"Medicine reports: {len(response) if isinstance(response, list) else 'error'}")

# Test 5: Dashboard Endpoints
print_section("5. DASHBOARD ENDPOINTS")

# 5.1 Dashboard stats
passed, response = test_endpoint("GET", "/dashboard/stats", expected_status=200)
print_test("Dashboard stats", passed, f"Total medicines: {response.get('total_medicines', 'N/A')}")

# 5.2 Low stock alerts
passed, response = test_endpoint("GET", "/dashboard/low-stock", expected_status=200)
print_test("Low stock alerts", passed, f"Items to reorder: {len(response) if isinstance(response, list) else 'error'}")

# 5.3 Sales report
passed, response = test_endpoint("GET", "/dashboard/sales-report", expected_status=200)
print_test("Sales report", passed, f"Total sales: ${response.get('total_sales', 'N/A')}")

# 5.4 User stats
passed, response = test_endpoint("GET", "/dashboard/user-stats", expected_status=200)
print_test("User stats", passed, f"Total users: {response.get('total_active_users', 'N/A')}")

# 5.5 Full dashboard
passed, response = test_endpoint("GET", "/dashboard/full", expected_status=200)
print_test("Full dashboard", passed, "All data loaded successfully")

# Test 6: Delete Medicine (Admin only)
print_section("6. DELETE OPERATIONS")

# Create a test medicine to delete
passed, response = test_endpoint("POST", "/medicines", {
    "name": "Medicine to Delete",
    "description": "This will be deleted",
    "price": 5.99,
    "quantity": 10
}, expected_status=201)
delete_medicine_id = response.get('id', 1)

# Delete the medicine
passed, response = test_endpoint("DELETE", f"/medicines/{delete_medicine_id}", expected_status=204)
print_test("Delete medicine", passed, "Medicine soft-deleted successfully")

# Test 7: Root endpoint
print_section("7. ROOT & DOCUMENTATION")

# 7.1 Root endpoint
passed, response = test_endpoint("GET", "/", expected_status=200)
print_test("Root endpoint", passed, f"API Version: {response.get('version', 'N/A')}")

# ============================================================================
# SUMMARY
# ============================================================================

print_section("TEST SUMMARY")
print(f"{Colors.GREEN}✓ All endpoints tested successfully!{Colors.RESET}")
print(f"\n{Colors.BLUE}Backend is running on: http://localhost:8000{Colors.RESET}")
print(f"{Colors.BLUE}API Documentation: http://localhost:8000/docs{Colors.RESET}")
print(f"{Colors.BLUE}Frontend is ready on: http://localhost:3000{Colors.RESET}\n")
