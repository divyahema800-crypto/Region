# Phase 5: Integration & Testing Specification

## Objective
Integrate frontend and backend, verify all acceptance criteria, and prepare for deployment.

## Testing Environment
- Backend running on `http://localhost:5000`
- Frontend running on `http://localhost:3000`
- Database: SQLite at `backend/region_directory.db`

## End-to-End Test Cases

### Test Case 1: Authentication Flow
1. Start backend: `python app.py`
2. Start frontend: `npm start`
3. Verify unauthenticated user sees Login page
4. Enter test credentials: email=`test@example.com`, password=`password123`
5. **Expected**: Successful login, redirect to Dashboard
6. Verify localStorage contains JWT token
7. Refresh page → Dashboard still visible (token restored)
8. Click Logout → Redirect to Login, token cleared

**Acceptance**: ✓ Login/logout flow working, tokens persisted

### Test Case 2: Add Person - Valid Case
1. Login to Dashboard
2. Click "Add" button on EO card
3. Fill form:
   - Employee ID: EMP001
   - Display Name: John Doe
   - Region: EO (auto-selected)
   - Manager ID: MGR001
   - Team: Backend Team
4. Click Save
5. **Expected**: Success message, redirect to Dashboard after 2 seconds

**Acceptance**: ✓ Person created in database, visible in EO region

### Test Case 3: Add Person - Validation Errors
1. Login to Dashboard
2. Click "Add" button on NAO card
3. Try to submit without filling any fields
4. **Expected**: Error messages below each required field
5. Fill Employee ID, but leave Display Name empty
6. Try to submit
7. **Expected**: Error message for Display Name field only

**Acceptance**: ✓ Field-level validation working correctly

### Test Case 4: Add Person - Duplicate Employee ID
1. Add person with Employee ID: EMP002
2. Try to add another person with same Employee ID: EMP002
3. **Expected**: 400 error message "Employee ID must be unique"

**Acceptance**: ✓ Uniqueness constraint enforced

### Test Case 5: Update Own Person Record
1. Logged-in user adds person record (created_by = current user_id)
2. Navigate to ViewPeople → EO region
3. Find the person just created, click to edit (or manually navigate to add with ID parameter)
4. Change Display Name from "John Doe" to "John Smith"
5. Click Save
6. **Expected**: Record updated, success message
7. Verify in ViewPeople that Display Name changed

**Acceptance**: ✓ Self-update working, updated_at timestamp changed

### Test Case 6: Cannot Update Someone Else's Record
1. User A creates Person record (employee_id: EMP003)
2. User B logs in and tries to update that record
3. **Expected**: 403 Forbidden error - "You can only update your own record"

**Acceptance**: ✓ Authorization check working

### Test Case 7: Search - Exact Employee ID Match
1. Dashboard with search bar
2. Type "EMP001" in search bar
3. **Expected**: Dropdown shows person with Employee ID exactly "EMP001"
4. Click result
5. **Expected**: Navigate to SearchResults showing matching person

**Acceptance**: ✓ Exact match search working

### Test Case 8: Search - Partial Display Name Match
1. Dashboard search bar
2. Type "john" (lowercase)
3. **Expected**: Dropdown shows all persons with "john" in display name (case-insensitive)
   - Examples: "John Doe", "john smith", "JOHN WATSON"
4. **Expected**: Multiple results if multiple matches

**Acceptance**: ✓ Partial name search working (case-insensitive)

### Test Case 9: View by Region - EO
1. Dashboard
2. Click "View" button on EO card
3. **Expected**: ViewPeople page showing only persons with region="EO"
4. Verify table shows correct columns: Employee ID, Display Name, Region, Manager ID, Team
5. All Region values should be "EO"

**Acceptance**: ✓ Region filtering working correctly

### Test Case 10: View by Region - NAO and AO
1. Repeat Test Case 9 for NAO card → only NAO records shown
2. Repeat Test Case 9 for AO card → only AO records shown

**Acceptance**: ✓ All region filters working

### Test Case 11: Dashboard Layout & UX
1. Login to Dashboard
2. **Expected Elements**:
   - Top bar with "Region Directory" title
   - Search bar in top bar
   - 3 region cards (EO, NAO, AO) displayed in main area
   - Each card has "Add" and "View" buttons
   - Logout button in top right
3. Verify responsive layout on mobile/tablet

**Acceptance**: ✓ Dashboard matches UI wireframe

### Test Case 12: Error Handling - Invalid Login
1. Enter wrong email: `invalid@example.com`
2. **Expected**: Error message "Invalid email or password"
3. Enter correct email but wrong password
4. **Expected**: Same error message (no distinction for security)

**Acceptance**: ✓ Error messages consistent and secure

### Test Case 13: Error Handling - Missing Fields
1. Try to access protected endpoint without token (e.g., via curl):
   ```bash
   curl http://localhost:5000/api/persons
   ```
2. **Expected**: 401 Unauthorized error

**Acceptance**: ✓ JWT protection active on all endpoints

### Test Case 14: Error Handling - Invalid Region
1. Add person form
2. Select invalid region (browser console hack)
3. **Expected**: Backend validation returns 400 "Region must be EO, NAO, or AO"
4. Frontend displays error message

**Acceptance**: ✓ Backend and frontend validation aligned

### Test Case 15: Data Persistence
1. Add 5 persons with mixed regions
2. Logout and login again
3. Search for each person → all still exist
4. View each region → correct persons visible
5. Database file `backend/region_directory.db` exists and contains data

**Acceptance**: ✓ Data persisted correctly

## Manual Verification Checklist

### Backend
- [ ] Flask app starts without errors: `python app.py`
- [ ] Database file created: `backend/region_directory.db`
- [ ] Test user seeded: `python -c "from seed_data import seed_test_data; seed_test_data()"`
- [ ] Health check endpoint works: GET `http://localhost:5000/api/health` → 200
- [ ] CORS configured correctly (frontend can make requests)
- [ ] JWT tokens expire after 24 hours (verify in token/config)

### Frontend
- [ ] React app starts: `npm start` → http://localhost:3000
- [ ] Build successful: `npm build` (no errors)
- [ ] Responsive on mobile (Chrome DevTools)
- [ ] LocalStorage clears on logout
- [ ] All components render without console errors

### Integration
- [ ] Frontend can call backend endpoints
- [ ] Tokens included in requests (Authorization header)
- [ ] CORS headers correct in responses
- [ ] Redirects work (login → dashboard → protected routes)

## Bug Fixes & Edge Cases

### Known Considerations
1. **Timing**: Search dropdown may have slight delay on slow connections
2. **Pagination**: Not implemented for MVP (limit 100 records per request)
3. **Browser compatibility**: Test on Chrome, Firefox, Safari
4. **Special characters**: Support for names with accents/special characters
5. **Whitespace**: Trim input fields before submission

## Performance Considerations
- [ ] Database indexes on `employee_id`, `region` for fast searches
- [ ] Limit search results to 50 matches in dropdown
- [ ] Lazy load person records by region
- [ ] Cache authentication state in component

## Deployment Checklist
- [ ] Remove debug mode: set `debug=False` in Flask
- [ ] Update JWT_SECRET_KEY from environment variable
- [ ] Use production database (PostgreSQL) for deployment
- [ ] Configure CORS for production domain
- [ ] Build React for production: `npm run build`
- [ ] Serve React build folder as static files
- [ ] Set up HTTPS for login page
- [ ] Document environment variables needed

## Testing Success Criteria
- All 15 test cases pass without errors
- No console errors in browser DevTools
- No errors in Flask server logs
- Database correctly stores and retrieves all data
- All acceptance criteria from specification met:
  - ✓ Login required for data visibility
  - ✓ Dashboard shows 3 region cards
  - ✓ Add/View/Search functionality working
  - ✓ Self-update capability working
  - ✓ Person records have all required fields
  - ✓ Modern UI with cards and buttons
  - ✓ Clear validation messages

## Regression Testing
- After any code changes, repeat at least test cases 1, 2, 7, 9 to ensure no breakage
- Before deployment, run all 15 test cases

## Load Testing (Optional)
- Simulate 100+ concurrent users
- Verify search performance with 10,000+ person records
- Monitor database query times
- Check for memory leaks in React components
