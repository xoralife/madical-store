# Pharmacy Management System - Complete Setup Guide

## ✅ What's Done
- [x] Database `pharmacy_db` created
- [x] All tables created (6 tables)
- [x] Roles seeded (admin, pharmacist, cashier)
- [x] Permissions seeded (6 permissions)
- [x] FastAPI backend code complete
- [x] All routers and endpoints ready

---

## 🚀 Next Steps - Start the Server

### Step 1: Install Required Python Packages
Open PowerShell/Command Prompt in the pharmacy directory and run:

```bash
pip install fastapi uvicorn sqlalchemy pymysql pydantic bcrypt passlib pyjwt python-dotenv pydantic-settings
```

### Step 2: Verify FastAPI App
Check that the app can be imported:

```bash
python -c "from main import app; print('FastAPI app loaded successfully!')"
```

### Step 3: Start FastAPI Server
Run the server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### Step 4: Access API Documentation
Open your browser and go to:
- **Interactive Docs (Swagger)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc
- **API Root**: http://localhost:8000/

---

## 🧪 Test Endpoints (From Browser or Postman)

### 1. Register a User
```
POST http://localhost:8000/auth/register
Content-Type: application/json

{
  "username": "admin_user",
  "email": "admin@pharmacy.com",
  "password": "password123",
  "role": "admin"
}
```

Response:
```json
{
  "id": 1,
  "username": "admin_user",
  "email": "admin@pharmacy.com",
  "is_active": true,
  "role_name": ["admin"],
  "created_at": "2025-06-28T10:30:00",
  "updated_at": "2025-06-28T10:30:00"
}
```

### 2. Login
```
POST http://localhost:8000/auth/login
Content-Type: application/json

{
  "email": "admin@pharmacy.com",
  "password": "password123"
}
```

Response:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "admin_user",
    "email": "admin@pharmacy.com",
    "is_active": true,
    "role_name": ["admin"],
    "created_at": "2025-06-28T10:30:00",
    "updated_at": "2025-06-28T10:30:00"
  }
}
```

### 3. Add Medicine (Use token from login response)
```
POST http://localhost:8000/medicines
Authorization: Bearer <YOUR_TOKEN_HERE>
Content-Type: application/json

{
  "name": "Aspirin",
  "description": "Pain reliever and fever reducer",
  "price": 5.99,
  "quantity": 100,
  "batch_number": "BATCH-001",
  "expiry_date": "2025-12-31"
}
```

### 4. Get All Medicines
```
GET http://localhost:8000/medicines
Authorization: Bearer <YOUR_TOKEN_HERE>
```

### 5. Make a Sale
```
POST http://localhost:8000/sales
Authorization: Bearer <YOUR_TOKEN_HERE>
Content-Type: application/json

{
  "medicine_id": 1,
  "quantity_sold": 5
}
```

### 6. Get Dashboard Stats
```
GET http://localhost:8000/dashboard/full
Authorization: Bearer <YOUR_TOKEN_HERE>
```

---

## 📋 Database Schema

Tables created:
1. **roles** - Admin, Pharmacist, Cashier
2. **permissions** - 6 permissions for different actions
3. **users** - User accounts
4. **medicines** - Inventory items
5. **sales** - Transaction records
6. **activity_logs** - Audit trail

---

## 🎯 API Endpoints Summary

### Auth Routes
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login & get token
- `GET /auth/me` - Get current user profile

### User Management (Admin only)
- `GET /users` - List all users
- `POST /users` - Create user
- `GET /users/{id}` - Get user details
- `PUT /users/{id}` - Update user
- `DELETE /users/{id}` - Delete user

### Medicine Management
- `POST /medicines` - Add medicine (Admin/Pharmacist)
- `GET /medicines` - List medicines
- `GET /medicines/{id}` - Get medicine details
- `PUT /medicines/{id}` - Update medicine (Admin/Pharmacist)
- `DELETE /medicines/{id}` - Delete medicine (Admin)

### Sales Management
- `POST /sales` - Make sale
- `GET /sales` - List all sales (Admin/Pharmacist)
- `GET /sales/my` - Get my sales
- `POST /sales/{id}/cancel` - Cancel sale
- `GET /sales/reports/daily` - Daily report
- `GET /sales/reports/monthly` - Monthly report
- `GET /sales/reports/by-medicine` - Sales by medicine

### Dashboard
- `GET /dashboard/stats` - Main statistics
- `GET /dashboard/low-stock` - Low stock alerts
- `GET /dashboard/sales-report` - Sales report
- `GET /dashboard/user-stats` - User statistics
- `GET /dashboard/full` - Complete dashboard

---

## ⚡ Quick Test with curl (if available)

```bash
# Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","email":"admin@pharmacy.com","password":"admin123","role":"admin"}'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@pharmacy.com","password":"admin123"}'

# Get root info
curl http://localhost:8000/
```

---

## 🛠️ Troubleshooting

**Error: No module named 'pymysql'**
```bash
pip install pymysql
```

**Error: Cannot connect to MySQL**
- Make sure Laragon is running with MySQL started
- Check `.env` file for correct connection string

**Error: Port 8000 already in use**
```bash
# Use different port
uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

---

## 📝 Test Accounts to Create

1. **Admin User**
   - Username: admin
   - Email: admin@pharmacy.com
   - Password: admin123
   - Role: admin

2. **Pharmacist User**
   - Username: pharmacist
   - Email: pharmacist@pharmacy.com
   - Password: pharmacist123
   - Role: pharmacist

3. **Cashier User**
   - Username: cashier
   - Email: cashier@pharmacy.com
   - Password: cashier123
   - Role: cashier

---

## ✅ Success Checklist

- [ ] FastAPI server running on http://localhost:8000
- [ ] Can access API docs at http://localhost:8000/docs
- [ ] Can register a new user
- [ ] Can login and get token
- [ ] Can add medicines
- [ ] Can make sales
- [ ] Can view dashboard stats

Once all these are working, the backend is complete and ready for frontend development!
