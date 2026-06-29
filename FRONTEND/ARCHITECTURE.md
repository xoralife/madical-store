# PharmaCare Frontend - Architecture & Extension Guide

## System Architecture

### High-Level Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                        Browser / React App                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────────┐          ┌──────────────────────┐     │
│  │  React Components    │          │   State Management   │     │
│  │  (Pages, Layouts)    │◄────────►│  (Zustand Store)     │     │
│  └──────────────────────┘          └──────────────────────┘     │
│           ▲                                                      │
│           │                                                      │
│           ▼                                                      │
│  ┌──────────────────────────────────────────────────────┐       │
│  │         Axios HTTP Client with Interceptors         │       │
│  │  - Request: Add Bearer token                        │       │
│  │  - Response: Handle 401 errors                      │       │
│  │  - Parse validation errors (422)                    │       │
│  └──────────────────────────────────────────────────────┘       │
│           ▲                                                      │
│           │ HTTP/JSON                                          │
└──────────│──────────────────────────────────────────────────────┘
           │
           │ http://127.0.0.1:8000
           ▼
┌─────────────────────────────────────────────────────────────────┐
│              FastAPI Backend / Python Server                     │
│                                                                   │
│  - /auth/register, /auth/login                                  │
│  - /medicines/ (GET, POST, PUT)                                │
│  - /sales/ (GET, POST)                                         │
└─────────────────────────────────────────────────────────────────┘
```

### Component Hierarchy

```
App
├── Router
├── ProtectedRoute
│   ├── Layout
│   │   ├── Header (with user info)
│   │   ├── Sidebar (navigation)
│   │   └── Main Content (pages)
│   │       ├── DashboardPage
│   │       ├── MedicinesPage
│   │       │   ├── MedicinesPage (list)
│   │       │   ├── AddMedicineModal
│   │       │   └── EditMedicineModal
│   │       ├── SalesPage
│   │       └── ProfilePage
│   └── ToastContainer (notifications)
├── LoginPage
└── RegisterPage
```

### State Management (Zustand)

```typescript
useAuthStore
├── State
│   ├── token: string | null
│   ├── user: UserResponse | null
│   ├── isLoading: boolean
│   └── error: string | null
└── Actions
    ├── setToken()
    ├── setUser()
    ├── login()    // Sets token & user, saves to localStorage
    ├── logout()   // Clears token & user from localStorage
    └── hydrate()  // Loads token & user from localStorage on app start
```

---

## File Organization & Responsibilities

### `/src/api/client.ts`
**Purpose**: Centralized API communication

**Key Features**:
- Axios instance with base URL configuration
- Request interceptor: adds Bearer token from localStorage
- Response interceptor: handles 401 errors globally
- Static method `parseValidationErrors()`: extracts field errors from 422 responses
- Methods: `register()`, `login()`, `getMedicines()`, `addMedicine()`, `updateMedicine()`, `getSales()`, `makeSale()`

**Usage**:
```typescript
import { apiClient } from '@/api/client';

// Make a call
const response = await apiClient.getMedicines();

// Handle errors
try {
  await apiClient.login({ username: 'user', password: 'pass' });
} catch (error) {
  const errors = apiClient.parseValidationErrors(error);
  console.log(errors); // { username: "Invalid credentials" }
}
```

### `/src/store/authStore.ts`
**Purpose**: Authentication state management

**Key Features**:
- Persistent storage in localStorage
- Hydration on app mount
- Login/logout actions
- Error tracking

**Usage**:
```typescript
import { useAuthStore } from '@/store/authStore';

const { token, user, login, logout, hydrate } = useAuthStore();

// In useEffect on app mount:
useEffect(() => { hydrate(); }, []);

// After successful login:
login(accessToken, userData);

// Logout:
logout();
```

### `/src/types/index.ts`
**Purpose**: TypeScript type definitions

**Exports**:
- `MedicineCreate`, `MedicineResponse`, `MedicineUpdate`
- `SaleCreate`, `SaleResponse`
- `UserCreate`, `UserLogin`, `UserResponse`, `TokenResponse`
- `ValidationError`, `HTTPValidationError`
- `AuthState`, `CartItem`

**Usage**:
```typescript
import { MedicineResponse, SaleCreate } from '@/types';

const medicines: MedicineResponse[] = [];
const sale: SaleCreate = { medicine_id: 1, quantity_sold: 2 };
```

### `/src/components/common/Layout.tsx`
**Purpose**: Main application shell

**Features**:
- Responsive sidebar (hamburger on mobile)
- Header with user info
- Navigation links
- Logout button
- Mobile overlay when sidebar open

### `/src/components/common/ProtectedRoute.tsx`
**Purpose**: Route guard for authenticated pages

**Behavior**:
- Checks if token & user exist in auth store
- Redirects to `/login` if not authenticated
- Renders children if authenticated

### `/src/pages/auth/LoginPage.tsx` & `RegisterPage.tsx`
**Purpose**: Authentication pages

**Features**:
- Form validation
- Error display per field
- API error handling
- Redirect on success
- Toast notifications

### `/src/pages/medicines/MedicinesPage.tsx`
**Purpose**: Medicines list and management

**Features**:
- Display medicines in responsive grid
- Search/filter by name or description
- Add medicine modal
- Edit medicine modal
- Low stock highlighting
- Delete button disabled (per requirements)

### `/src/pages/medicines/AddMedicineModal.tsx` & `EditMedicineModal.tsx`
**Purpose**: Forms for adding/editing medicines

**Features**:
- Form validation
- Date picker for expiry_date
- Error display
- API integration
- Success callback

### `/src/pages/sales/SalesPage.tsx`
**Purpose**: Point of Sale interface

**Features**:
- Medicine search/filter
- Shopping cart on right sidebar
- Add/remove items
- Quantity adjustment
- Real-time total calculation
- Checkout processing
- Cart persistence during session

### `/src/pages/auth/DashboardPage.tsx`
**Purpose**: Admin dashboard

**Features**:
- Key metrics cards
- Recent sales table
- Low stock alerts
- Revenue tracking
- Skeleton loading states

### `/src/pages/profile/ProfilePage.tsx`
**Purpose**: User profile display

**Features**:
- User information display
- Role badges
- Account status

---

## Adding New Features

### Example 1: Add a New Page

1. **Create page file**:
   ```typescript
   // src/pages/reports/ReportsPage.tsx
   export function ReportsPage() {
     return <div>Reports</div>;
   }
   ```

2. **Add to App.tsx routing**:
   ```typescript
   <Route
     path="/reports"
     element={
       <ProtectedRoute>
         <Layout>
           <ReportsPage />
         </Layout>
       </ProtectedRoute>
     }
   />
   ```

3. **Add to Layout sidebar**:
   ```typescript
   const navItems = [
     // ...existing items...
     { label: 'Reports', path: '/reports', roles: ['admin'] },
   ];
   ```

### Example 2: Add a New API Endpoint

1. **Add method to apiClient**:
   ```typescript
   // In src/api/client.ts
   getReports() {
     return this.axiosInstance.get('/reports/');
   }
   ```

2. **Use in component**:
   ```typescript
   const [reports, setReports] = useState([]);
   
   useEffect(() => {
     apiClient.getReports()
       .then(res => setReports(res.data))
       .catch(err => toast.error('Failed to load reports'));
   }, []);
   ```

### Example 3: Add New Store (Zustand)

```typescript
// src/store/reportStore.ts
import { create } from 'zustand';

export const useReportStore = create((set) => ({
  reports: [],
  filter: 'monthly',
  
  setReports: (reports) => set({ reports }),
  setFilter: (filter) => set({ filter }),
}));
```

### Example 4: Add Form Component with Validation

```typescript
// src/components/ReportFilter.tsx
import { useReportStore } from '@/store/reportStore';

export function ReportFilter() {
  const { filter, setFilter } = useReportStore();
  
  return (
    <select value={filter} onChange={(e) => setFilter(e.target.value)}>
      <option value="daily">Daily</option>
      <option value="monthly">Monthly</option>
      <option value="yearly">Yearly</option>
    </select>
  );
}
```

---

## Error Handling Strategy

### Request Interceptor
```typescript
config.headers.Authorization = `Bearer ${token}`;
return config;
```
→ Always includes auth token

### Response Interceptor
```typescript
if (error.response?.status === 401) {
  localStorage.removeItem('access_token');
  window.location.href = '/login';
}
```
→ Global 401 handling (auto logout)

### Validation Error Parsing
```typescript
if (error.response?.status === 422) {
  const errors = {};
  error.response.data.detail.forEach(err => {
    errors[err.loc[1]] = err.msg;
  });
  return errors;
}
```
→ Converts to field-level errors

### Component Error Handling
```typescript
try {
  await apiCall();
  toast.success('Success!');
} catch (error) {
  const errors = apiClient.parseValidationErrors(error);
  setErrors(errors);
  toast.error(errors.general || 'Failed');
}
```
→ Display errors in forms and toasts

---

## Performance Optimization Tips

1. **Lazy Loading Routes**:
   ```typescript
   const ReportsPage = lazy(() => import('@/pages/reports/ReportsPage'));
   ```

2. **Memoize Components**:
   ```typescript
   export const MedicineCard = memo(function MedicineCard({ data }) {
     return <div>{data.name}</div>;
   });
   ```

3. **Optimize Re-renders**:
   - Use `useCallback` for event handlers
   - Use `useMemo` for expensive computations
   - Avoid inline object/array literals in dependencies

4. **Request Deduplication**:
   - Already handled by Axios
   - Consider React Query for advanced caching

---

## Deployment Checklist

- [ ] Run `npm run lint` - no errors
- [ ] Run `npm run build` - completes successfully
- [ ] Test build: `npm run preview`
- [ ] Verify all API endpoints work
- [ ] Test in production-like environment
- [ ] Configure backend CORS for production domain
- [ ] Update API_BASE_URL for production
- [ ] Test authentication flow end-to-end
- [ ] Check responsive design on real devices
- [ ] Performance audit with DevTools
- [ ] Security audit: no sensitive data in code
- [ ] Update README with deployment instructions

---

## Debugging Tips

### Enable Request/Response Logging
```typescript
// In src/api/client.ts, add before interceptors:
this.axiosInstance.interceptors.response.use(
  (response) => {
    console.log('✓', response.config.url, response.status);
    return response;
  }
);
```

### Check Store State
```typescript
// In browser console:
import { useAuthStore } from '@/store/authStore';
console.log(useAuthStore.getState());
```

### React DevTools
- Install React DevTools browser extension
- Inspect component hierarchy
- Check props and state
- Profile performance

---

## Testing Checklist

- [ ] Auth: register, login, logout
- [ ] Auth: invalid credentials show error
- [ ] Auth: token persists on refresh
- [ ] Auth: 401 redirects to login
- [ ] Medicines: load list
- [ ] Medicines: add new
- [ ] Medicines: edit existing
- [ ] Medicines: search/filter
- [ ] Sales: add to cart
- [ ] Sales: adjust quantity
- [ ] Sales: remove from cart
- [ ] Sales: checkout processes
- [ ] Sales: stock updates
- [ ] Dashboard: metrics display
- [ ] Dashboard: alerts show
- [ ] Profile: info displays
- [ ] Mobile: sidebar collapses
- [ ] Mobile: all pages readable
- [ ] Mobile: touch interactions work

---

**Last Updated**: 2026-06-28
**Status**: ✅ Complete & Ready for Production
