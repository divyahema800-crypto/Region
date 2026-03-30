# Phase 4: React Frontend Components Specification

## Objective
Build React UI components for login, dashboard, add person form, and view people by region.

## Project Structure
```
frontend/src/
├── components/
│   ├── Login.tsx              # Login form component
│   ├── Dashboard.tsx          # Main dashboard with region cards
│   ├── AddPerson.tsx          # Add/update person form
│   ├── ViewPeople.tsx         # View people by region
│   ├── SearchResults.tsx      # Search results display
│   └── ProtectedRoute.tsx     # Route guard for authenticated pages
├── hooks/
│   └── useAuth.ts             # Custom hook for auth state and operations
├── services/
│   └── api.ts                 # Axios configuration and API calls
├── App.tsx                    # Main app with routing
├── index.tsx                  # React root
└── App.css                    # Global styles
```

## Environment Setup
- TypeScript enabled
- React Router v6 for navigation
- Axios for HTTP requests with JWT interceptor
- localStorage for JWT token persistence

## Component Specifications

### 1. API Service (`src/services/api.ts`)
- **axios instance**: Configure base URL to `http://localhost:5000/api`
- **Request interceptor**: Attach JWT token from localStorage to `Authorization: Bearer {token}` header
- **Response interceptor**: Handle 401 responses by clearing token and redirecting to login
- **API methods**:
  - `login(email: string, password: string)` - POST /auth/login
  - `addPerson(data: PersonData)` - POST /persons
  - `updatePerson(id: number, data: PersonData)` - PUT /persons/{id}
  - `searchPersons(query: string)` - GET /persons/search?query={query}
  - `getPersonsByRegion(region: string)` - GET /persons/region/{region}
  - `getAllPersons()` - GET /persons

### 2. useAuth Hook (`src/hooks/useAuth.ts`)
- **State**:
  - `isAuthenticated: boolean` - true if valid JWT token exists
  - `userId: number | null` - current user ID
  - `email: string | null` - current user email
  - `loading: boolean` - loading state
  - `error: string | null` - error message
- **Methods**:
  - `login(email: string, password: string)` - Authenticate user, store token
  - `logout()` - Clear token and auth state
  - `getToken()` - Retrieve stored JWT token
- **Effects**: Check token validity on mount, restore user session if token exists

### 3. Login Component (`src/components/Login.tsx`)
- **UI Elements**:
  - Title: "Region Directory"
  - Email input field (type="email", placeholder="Email address")
  - Password input field (type="password", placeholder="Password")
  - Login button (disabled during loading)
  - Error message display (red text)
- **Behavior**:
  - On submit: Call `login()` from useAuth hook
  - On success: Redirect to Dashboard
  - On error: Display error message
  - Show loading spinner during login
- **Styling**: Center card layout, modern clean design

### 4. Dashboard Component (`src/components/Dashboard.tsx`)
- **UI Elements**:
  - Top bar with:
    - App title: "Region Directory"
    - Search bar (placeholder: "Search by Employee ID or Name")
  - Three region cards (EO, NAO, AO):
    - Card title (region name)
    - "Add" button (navy blue)
    - "View" button (gray)
  - Logout button (top right)
- **Search Behavior**:
  - On search input: Show dropdown with results or "No results" message
  - On result click: Navigate to SearchResults component
  - Clear search on dashboard load
- **Navigation**:
  - "Add" button → AddPerson component with region pre-selected
  - "View" button → ViewPeople component with region pre-selected
  - Logout → Clear token and redirect to Login
- **Protected**: Redirect to Login if not authenticated

### 5. AddPerson Component (`src/components/AddPerson.tsx`)
- **UI Elements**:
  - Form title: "Add New Person" or "Update Person"
  - Form fields:
    - Employee ID (required, text input)
    - Display Name (required, text input)
    - Region (required, dropdown: EO, NAO, AO)
    - Manager ID (required, text input)
    - Team (required, text input)
  - Buttons:
    - Save button (blue, submits form)
    - Cancel button (gray, returns to Dashboard)
  - Validation error messages (red text under each field)
- **Behavior**:
  - Pre-select region if passed from Dashboard
  - On submit: Validate all fields, POST/PUT to API
  - On success: Show success message, return to Dashboard after 2 seconds
  - On error: Display field-specific error messages
  - Show loading state during submission
- **Validation**:
  - All fields required
  - Region must be valid selection
  - Employee ID format validation (alphanumeric/dash/underscore)

### 6. ViewPeople Component (`src/components/ViewPeople.tsx`)
- **UI Elements**:
  - Page title: "People in {Region}"
  - Region tabs or dropdown (EO, NAO, AO)
  - Table/List display with columns:
    - Employee ID
    - Display Name
    - Region
    - Manager ID
    - Team
  - Back to Dashboard button
  - Search bar (remains accessible)
- **Behavior**:
  - Load persons for selected region on mount
  - On tab/dropdown change: Reload data for new region
  - Display loading spinner while fetching
  - Display "No people found in this region" if empty
  - On row click: Optionally show detail or allow edit
- **Pagination** (Optional for MVP): Show 10 records per page

### 7. SearchResults Component (`src/components/SearchResults.tsx`)
- **UI Elements**:
  - Page title: "Search Results"
  - Search query display: "Results for: {query}"
  - Table/List with same columns as ViewPeople
  - "New Search" button
  - Back to Dashboard button
- **Behavior**:
  - Display search results from query parameter
  - Loading spinner while fetching
  - Display "No results found" if empty
  - Handle both exact (employee_id) and partial (name) matches

### 8. ProtectedRoute Component (`src/components/ProtectedRoute.tsx`)
- **Behavior**:
  - Check if user is authenticated
  - If authenticated: Render component
  - If not authenticated: Redirect to Login page
  - Show loading spinner while checking auth

## Styling Requirements
- **Theme**: Modern enterprise dashboard
  - Primary color: Navy blue (#003366)
  - Secondary color: Light gray (#f5f5f5)
  - Accent color: Green (#00a86b)
- **Components**: Cards, buttons with hover effects, clean typography
- **Responsive**: Mobile-friendly design with flexbox/grid
- **Cards**: Box shadow, rounded corners, padding
- **Inputs**: Border, focus state, validation error state (red)
- **Tables**: Striped rows, hover effect on rows

## Error Handling
- **Network errors**: Display "Network error. Please try again."
- **Invalid credentials**: Display "Invalid email or password"
- **Validation errors**: Display field-specific messages
- **Server errors**: Display "Server error. Please try again."
- **Expired token**: Auto-logout and redirect to login

## Testing Checklist
- Login flow: Enter credentials → Dashboard
- Invalid login: Show error message
- Dashboard: See 3 region cards with Add/View buttons
- Search: Type in search bar → see dropdown results
- Add Person: Fill form → Save → success message → return to Dashboard
- Add Person validation: Leave field blank → show error
- View EO/NAO/AO: See only persons from selected region
- Update own person: Edit and save changes
- Logout: Return to login page
- Protected routes: Unauthenticated user redirected to Login
- Token expires: Auto-logout and redirect

## Framework Notes
- Use React Router v6 (useNavigate, useParams, <Navigate>)
- Use localStorage for JWT token: `localStorage.setItem('token', token)`
- Use fetch or Axios for API calls (Axios recommended with interceptors)
- TypeScript throughout for type safety
- Use React hooks: useState, useEffect, useContext
