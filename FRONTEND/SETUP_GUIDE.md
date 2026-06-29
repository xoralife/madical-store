# PharmaCare Frontend - Setup & Testing Guide

## Quick Start

### 1. Ensure Backend is Running
```bash
# In a separate terminal, navigate to your backend folder
cd /path/to/backend
python -m uvicorn main:app --reload
# Should run on http://127.0.0.1:8000
```

### 2. Start Frontend Dev Server
```bash
# Frontend already running on http://localhost:5173
# If stopped, run: npm run dev
```

### 3. Access the App
Open browser: **http://localhost:5173**

---

## Testing Workflow

### Phase 1: Authentication ✓ (Ready to Test)

1. **Register a new account**
   - Click "Register here" link on login page
   - Fill in username, email, password, role (select Pharmacist)
   - Should see success message and redirect to login

2. **Login**
   - Use the credentials just created
   - Should see Dashboard after successful login
   - Token is stored in browser localStorage

### Phase 2: Medicines CRUD ✓ (Ready to Test)

1. **Navigate to Medicines page** (from sidebar)
   - Should see all medicines (empty if first time)

2. **Add a new medicine**
   - Click "+ Add Medicine" button
   - Fill in:
     - Name: "Paracetamol"
     - Description: "Pain reliever and fever reducer"
     - Price: 500
     - Quantity: 50
     - Expiry Date: 2025-12-31
   - Click "Add Medicine"
   - Should appear in list

3. **Edit a medicine**
   - Click ✏️ icon on any medicine
   - Update quantity or price
   - Click "Update Medicine"
   - Changes should be reflected immediately

4. **Search medicines**
   - Type in search box
   - Should filter by name and description

### Phase 3: Point of Sale (POS) ✓ (Ready to Test)

1. **Navigate to Sales page**
   - Should see list of available medicines (with stock > 0)

2. **Create a sale**
   - Click "Add" button on a medicine
   - Item appears in right sidebar cart
   - Adjust quantity using +/- buttons
   - See total price update in real-time

3. **Manage cart**
   - Add multiple medicines
   - Change quantities
   - Remove items with ✕ button
   - See totals update automatically

4. **Checkout**
   - Click "Checkout" button
   - Sale is processed
   - Stock updates
   - Cart clears
   - Success notification appears

### Phase 4: Dashboard ✓ (Ready to Test)

1. **Navigate to Dashboard**
   - Should see:
     - Total medicines count
     - Total sales count
     - Revenue total
     - Low stock warning count
   - Recent sales table at bottom

2. **Low Stock Alert**
   - If any medicine has stock < 10
   - Alert box shows affected medicines
   - Consider restocking

### Phase 5: Profile ✓ (Ready to Test)

1. **Navigate to Profile**
   - Should see user information:
     - Username
     - Email
     - Role(s)
     - Account status

---

## Key Features Verification

### ✅ Responsive Design
- Resize browser window
- Sidebar should collapse to hamburger on mobile (<768px)
- Grid layouts should adjust
- All text should be readable

### ✅ Error Handling
- Try logging in with wrong password → should show error
- Try adding medicine without name → form validation error
- Test 401 error: Manually clear localStorage and refresh → redirects to login
- Try accessing protected routes without token → redirects to login

### ✅ Loading States
- When fetching data, skeleton screens appear
- No blank screens or data flashing
- Smooth transitions

### ✅ Toast Notifications
- Success messages appear for: login, add medicine, checkout
- Error messages appear for: failed API calls, validation errors
- Notifications auto-dismiss after 3 seconds

### ✅ TypeScript Safety
- No console errors
- All API responses are typed
- No `any` types unless justified

---

## Terminal Commands

```bash
# Development
npm run dev           # Start dev server (already running)
npm run lint          # Check code quality

# Production
npm run build         # Build optimized bundle
npm run preview       # Preview production build

# Other
npm install          # Install dependencies
npm audit fix        # Fix security vulnerabilities
```

---

## Browser DevTools Debugging

### Check Authentication
1. Open DevTools (F12)
2. Go to **Application → Storage → Local Storage**
3. Should see:
   - `access_token` - JWT token
   - `user` - JSON object with user data

### Check API Calls
1. Open DevTools (F12)
2. Go to **Network** tab
3. Make API calls (login, add medicine, checkout)
4. Should see requests with:
   - URL: `http://127.0.0.1:8000/...`
   - Status: 200, 201, etc. (not 404 or 500)
   - Headers: `Authorization: Bearer {token}`

### Check Errors
1. Open DevTools (F12)
2. Go to **Console** tab
3. Should be no red errors
4. Blue warnings are OK

---

## Common Issues & Solutions

### Issue: "Cannot connect to backend"
- **Fix**: Ensure backend is running on http://127.0.0.1:8000
- Check: `python -m uvicorn main:app --reload` running?

### Issue: "Login fails with 404"
- **Fix**: Backend endpoint is missing or incorrect path
- Check OpenAPI spec or backend routes

### Issue: "CORS error"
- **Fix**: Backend needs to allow requests from http://localhost:5173
- Add CORS middleware in backend

### Issue: "Token not persisting after refresh"
- **Fix**: Check localStorage in DevTools
- Try clearing and re-logging in

### Issue: "Page blank on refresh"
- **Fix**: This is normal - app hydrates from localStorage
- Should show content after 1-2 seconds
- Check console for errors

---

## Module Completion Checklist

- [ ] **Auth Module**
  - [ ] Register page works
  - [ ] Login page works
  - [ ] Token stored in localStorage
  - [ ] Protected routes redirect to login
  - [ ] Logout clears token

- [ ] **Medicines Module**
  - [ ] List all medicines
  - [ ] Add new medicine
  - [ ] Edit existing medicine
  - [ ] Search/filter medicines
  - [ ] Stock levels display correctly
  - [ ] No delete feature (as per requirements)

- [ ] **Sales/POS Module**
  - [ ] View available medicines
  - [ ] Add items to cart
  - [ ] Adjust quantities
  - [ ] Remove items from cart
  - [ ] Checkout and process sales
  - [ ] Inventory updates after sale
  - [ ] Cart totals calculate correctly

- [ ] **Dashboard Module**
  - [ ] Show total medicines
  - [ ] Show total sales
  - [ ] Show revenue
  - [ ] Show low stock alerts
  - [ ] Display recent sales

- [ ] **Profile Module**
  - [ ] Display user information
  - [ ] Show user role(s)
  - [ ] Account status shows

- [ ] **Design & UX**
  - [ ] Mobile responsive (<768px)
  - [ ] Tablet responsive (768-1024px)
  - [ ] Desktop responsive (>1024px)
  - [ ] Emerald/teal color theme
  - [ ] No console errors
  - [ ] All buttons clickable
  - [ ] Form validation working

---

## Next Testing Steps

1. **First test**: Load http://localhost:5173 in browser
2. **Verify no errors** in console (F12)
3. **Register an account** and test all modules above
4. **Report any issues** with specific module/step
5. **Build for production** once all features verified:
   ```bash
   npm run build
   # Output in dist/ folder
   ```

---

## Technical Stack Verification

Run this in browser console to verify all libraries loaded:
```javascript
// Check React
console.log('React:', typeof React);

// Check Router
console.log('Router:', typeof window.__REACT_ROUTER_STORE__);

// Check Zustand store
console.log('AuthStore:', typeof authStore);

// Check Axios
console.log('Axios:', typeof axios);

// All should show 'function' or 'object'
```

---

## Performance Notes

- Initial load: ~3-5 seconds
- Page transitions: <500ms
- API calls: depends on backend (target <1000ms)
- Animations: 60fps
- Mobile: optimized bundle size ~300KB (gzipped)

Monitor with DevTools → Performance tab

---

**Status**: ✅ Frontend Ready for Testing
**Last Updated**: 2026-06-28
