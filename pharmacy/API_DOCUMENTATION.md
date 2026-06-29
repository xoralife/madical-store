## Pharmacy Management System - API Endpoints

### Authentication Endpoints
- POST /auth/register - Register new user
- POST /auth/login - Login and get JWT token
- GET /auth/me - Get current user profile

### User Management Endpoints (Admin only)
- GET /users - List all users (paginated)
- POST /users - Create new user
- GET /users/{user_id} - Get user details
- PUT /users/{user_id} - Update user
- DELETE /users/{user_id} - Soft delete user
- GET /users/profile/me - Get my profile

### Medicine Management Endpoints
- POST /medicines - Add medicine (Admin/Pharmacist)
- GET /medicines - List medicines (paginated, searchable)
- GET /medicines/{medicine_id} - Get medicine details
- PUT /medicines/{medicine_id} - Update medicine (Admin/Pharmacist)
- DELETE /medicines/{medicine_id} - Delete medicine (Admin only)
- GET /medicines/low-stock/alert - Get low stock medicines

### Sales Management Endpoints
- POST /sales - Make sale (all authenticated users)
- GET /sales - List all sales (Admin/Pharmacist)
- GET /sales/my - Get current user's sales
- GET /sales/{sale_id} - Get sale details
- POST /sales/{sale_id}/cancel - Cancel sale with reason
- GET /sales/reports/daily - Daily sales report
- GET /sales/reports/monthly - Monthly sales report
- GET /sales/reports/by-medicine - Sales by medicine

### Dashboard Endpoints (Admin/Pharmacist only)
- GET /dashboard/stats - Main statistics
- GET /dashboard/low-stock - Low stock medicines
- GET /dashboard/sales-report - Sales statistics
- GET /dashboard/user-stats - User statistics by role
- GET /dashboard/full - Complete dashboard data

### Data Models

**User**
- id, username, email, is_active, role_name, permissions, created_at, updated_at

**Medicine**
- id, name, description, price, quantity, batch_number, expiry_date, is_active, created_at, updated_at

**Sale**
- id, medicine_id, user_id, quantity_sold, total_price, is_cancelled, cancellation_reason, sale_date, created_at, updated_at

**Role Types**
- admin (full access)
- pharmacist (manage medicines, make sales, view reports)
- cashier (make sales, view own sales)

### Key Features
✅ JWT Authentication
✅ Role-Based Access Control
✅ Pagination & Search
✅ Soft Deletes
✅ Activity Logging
✅ Sales Cancellation with Reason
✅ Low Stock Alerts
✅ Sales Reports
✅ Dashboard Statistics
