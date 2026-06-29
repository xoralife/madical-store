# PharmaCare - Pharmacy Management System Frontend

A modern, responsive React TypeScript frontend for the Pharmacy Management System with comprehensive POS (Point of Sale) functionality.

## Features

✅ **Authentication**
- User login and registration
- JWT token management
- Role-based access control (Admin, Pharmacist, Cashier)
- Automatic logout on token expiration

✅ **Medicines Management**
- View all medicines with stock levels
- Add new medicines with description, price, quantity, and expiry date
- Edit existing medicines (update stock, price, expiry)
- Search and filter medicines
- Low stock alerts

✅ **Point of Sale (POS)**
- Shopping cart interface
- Add/remove items from cart
- Adjust quantities
- Real-time total calculations
- Checkout and complete sales
- Inventory updates on sale

✅ **Dashboard**
- Overview of total medicines and sales
- Recent sales history
- Revenue tracking
- Low stock alerts

✅ **User Profile**
- View profile information
- Display user role(s)

✅ **Responsive Design**
- Mobile-first approach
- Sidebar collapses to hamburger menu on mobile
- Responsive grid layouts
- Professional emerald/teal medical theme

## Tech Stack

- **React 18** - UI framework
- **TypeScript** - Type-safe development
- **Vite** - Lightning-fast build tool
- **React Router v6** - Client-side routing
- **Axios** - HTTP client with interceptors
- **Zustand** - State management
- **TailwindCSS** - Utility-first CSS
- **React Toastify** - Toast notifications

## Project Structure

```
src/
├── api/
│   └── client.ts          # Axios configuration & API endpoints
├── components/
│   └── common/            # Reusable components
│       ├── Layout.tsx     # Main app layout
│       ├── ProtectedRoute.tsx
│       └── Skeleton.tsx   # Loading skeleton screens
├── hooks/                 # Custom React hooks
├── pages/
│   ├── auth/              # Login & Register
│   ├── medicines/         # Medicines CRUD
│   ├── sales/             # POS/Sales page
│   └── profile/           # User profile
├── store/
│   └── authStore.ts       # Zustand auth store
├── types/
│   └── index.ts           # TypeScript interfaces
├── utils/                 # Utility functions
├── App.tsx                # Main app routing
├── main.tsx               # Entry point
└── index.css              # Global styles
```

## Setup

### Prerequisites
- Node.js 16+ and npm/yarn
- Running backend server at `http://127.0.0.1:8000`

### Installation

1. **Install dependencies**
   ```bash
   npm install
   ```

2. **Configure environment (optional)**
   ```bash
   cp .env.example .env.local
   ```
   The API client defaults to `http://127.0.0.1:8000`

## Development

### Start Development Server
```bash
npm run dev
```
The app will open at `http://localhost:5173` (or next available port)

### Build for Production
```bash
npm run build
```
Output goes to the `dist/` directory

### Preview Production Build
```bash
npm run preview
```

### Linting
```bash
npm run lint
```

## API Integration

The frontend connects to the backend API with these key features:

### Automatic Features
- **Request interceptor**: Adds Bearer token to all requests
- **Response interceptor**: Handles 401 errors (clears token, redirects to login)
- **Validation error parsing**: Extracts field-level errors from 422 responses
- **Error notifications**: Toast notifications for all errors

### Available API Endpoints
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `GET /medicines/` - Get all medicines
- `POST /medicines/` - Add new medicine
- `PUT /medicines/{id}` - Update medicine
- `GET /sales/` - Get all sales
- `POST /sales/` - Make a sale

## Authentication Flow

1. User registers/logs in
2. Backend returns JWT access token
3. Token stored in localStorage
4. Token automatically included in all API requests
5. On 401 response, token is cleared and user redirected to login

## Error Handling

### Global Error Handling
- **401 Unauthorized**: Auto-logout and redirect to login
- **422 Validation Error**: Field-level errors displayed in forms
- **Network/Server Errors**: Toast notifications with user-friendly messages
- **No blank screens**: Loading states use skeleton screens

## Build Pipeline

```bash
# Development
npm run dev          # Start Vite dev server

# Production
npm run build        # TypeScript check + Vite build
npm run preview      # Preview production build locally
npm run lint         # Check code quality
```

## Performance & Responsiveness

- **60fps animations** with CSS transforms
- **Mobile responsive** - optimized for all screen sizes
- **Lazy loading** of pages via React Router
- **Efficient state management** with Zustand
- **Request deduplication** with Axios

## Mobile Responsiveness Breakpoints

- **Mobile (<768px)**: Single column, hamburger menu
- **Tablet (768–1024px)**: 2-column grids, visible sidebar
- **Desktop (>1024px)**: 3–4 column grids, persistent sidebar

## Security Notes

⚠️ **Frontend-only Role Checks**: Role-based UI is for UX only. Real security is enforced on the backend via 401/403 responses.

## Troubleshooting

### Port Already in Use
```bash
# Use different port
npm run dev -- --port 3000
```

### CORS Issues
Ensure backend is running and configured to accept requests from `http://localhost:5173`

### Token Not Working
1. Check browser DevTools → Application → localStorage
2. Verify token is being sent in requests (Network tab)
3. Restart dev server and re-login

### Build Fails
```bash
# Clean and rebuild
rm -rf node_modules dist
npm install
npm run build
```

## Testing Workflow

1. **Start Backend** (on separate terminal)
   ```bash
   cd /path/to/backend
   python -m uvicorn main:app --reload
   ```

2. **Start Frontend** (on separate terminal)
   ```bash
   npm install  # first time only
   npm run dev
   ```

3. **Test the flow**
   - Register a new user
   - Login with credentials
   - Add medicines
   - Create a sale
   - View dashboard and profile

## TODO / Future Enhancements

- [ ] Add edit user profile functionality
- [ ] Medicine categories and filtering
- [ ] Sales analytics and reporting
- [ ] Customer management
- [ ] Receipt printing/PDF export
- [ ] Dark mode theme
- [ ] Multi-language support
- [ ] Advanced inventory forecasting
- [ ] Bulk medicine import/export
- [ ] Email notifications for low stock
