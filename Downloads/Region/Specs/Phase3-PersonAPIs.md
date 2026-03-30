# Phase 3: Person Management APIs Specification

## Objective
Implement CRUD operations and search for person records with JWT protection.

## Requirements

### 1. Add/Update Person Endpoint (`backend/routes/person_routes.py`)

#### Create Person - `POST /api/persons`
- **Protected**: Yes (requires valid JWT)
- **Request Body**:
  ```json
  {
    "employee_id": "EMP001",
    "display_name": "John Doe",
    "region": "EO",
    "manager_id": "MGR001",
    "team": "Backend Team"
  }
  ```
- **Success Response (201)**:
  ```json
  {
    "id": 1,
    "employee_id": "EMP001",
    "display_name": "John Doe",
    "region": "EO",
    "manager_id": "MGR001",
    "team": "Backend Team",
    "created_at": "2026-03-31T10:30:00",
    "updated_at": "2026-03-31T10:30:00"
  }
  ```
- **Error Responses**:
  - 400: Missing required field (employee_id, display_name, region, manager_id, team)
  - 400: Invalid region (must be EO, NAO, or AO)
  - 400: Duplicate employee_id
  - 401: Unauthorized (no valid JWT token)
  - 500: Server error

#### Update Person - `PUT /api/persons/{person_id}`
- **Protected**: Yes (requires valid JWT)
- **Authorization**: Only the creator (user who created the record) can update
- **Request Body**: Same as POST (can update any field)
- **Success Response (200)**: Updated person object
- **Error Responses**:
  - 400: Missing required field or invalid region
  - 401: Unauthorized (no valid JWT token)
  - 403: Forbidden (user is not the creator)
  - 404: Person not found
  - 400: Duplicate employee_id (when updating to an existing employee_id not belonging to this person)
  - 500: Server error

### 2. Search Endpoint - `GET /api/persons/search`
- **Protected**: Yes (requires valid JWT)
- **Query Parameter**: `query` (required)
- **Search Logic**:
  - Exact match on `employee_id` (case-sensitive)
  - Case-insensitive partial match on `display_name`
  - Return all matches
- **Success Response (200)**:
  ```json
  [
    {
      "id": 1,
      "employee_id": "EMP001",
      "display_name": "John Doe",
      "region": "EO",
      "manager_id": "MGR001",
      "team": "Backend Team",
      "created_at": "2026-03-31T10:30:00",
      "updated_at": "2026-03-31T10:30:00"
    }
  ]
  ```
- **Error Responses**:
  - 400: Missing query parameter
  - 401: Unauthorized
  - 200: Empty array if no matches
  - 500: Server error

### 3. View by Region Endpoint - `GET /api/persons/region/{region}`
- **Protected**: Yes (requires valid JWT)
- **Path Parameter**: `region` (EO, NAO, or AO)
- **Success Response (200)**:
  ```json
  [
    {
      "id": 1,
      "employee_id": "EMP001",
      "display_name": "John Doe",
      "region": "EO",
      "manager_id": "MGR001",
      "team": "Backend Team",
      "created_at": "2026-03-31T10:30:00",
      "updated_at": "2026-03-31T10:30:00"
    }
  ]
  ```
- **Error Responses**:
  - 400: Invalid region (must be EO, NAO, or AO)
  - 401: Unauthorized
  - 200: Empty array if no persons in region
  - 500: Server error

### 4. Get All Persons Endpoint - `GET /api/persons`
- **Protected**: Yes (requires valid JWT)
- **Query Parameters** (optional):
  - `region`: Filter by region (EO, NAO, or AO)
  - `page`: Pagination page (default 1)
  - `limit`: Number of records per page (default 100)
- **Success Response (200)**:
  ```json
  [
    {
      "id": 1,
      "employee_id": "EMP001",
      "display_name": "John Doe",
      "region": "EO",
      "manager_id": "MGR001",
      "team": "Backend Team",
      "created_at": "2026-03-31T10:30:00",
      "updated_at": "2026-03-31T10:30:00"
    }
  ]
  ```

## Validation Rules
1. **employee_id**: Required, unique, alphanumeric/dash/underscore allowed
2. **display_name**: Required, non-empty string
3. **region**: Required, must be exactly "EO", "NAO", or "AO"
4. **manager_id**: Required, non-empty string (format: alphanumeric/dash/underscore)
5. **team**: Required, non-empty string

## Error Messages
- "Employee ID is required" - if employee_id missing
- "Employee ID must be unique" - if duplicate
- "Display Name is required" - if display_name missing
- "Region is required" - if region missing
- "Region must be EO, NAO, or AO" - if invalid region
- "Manager ID is required" - if manager_id missing
- "Team is required" - if team missing
- "Person not found" - if person_id does not exist
- "You can only update your own record" - if not authorized to update
- "Query parameter 'query' is required" - if search query missing
- "Invalid region parameter" - if region not EO/NAO/AO in path

## Database Constraints
- employee_id must be unique (upsert not allowed; update only)
- created_by must be set to current user_id
- created_at is immutable (set once at creation)
- updated_at auto-updates on modification

## Integration Notes
- Phase 3 depends on Phase 2 (JWT middleware must be implemented)
- All endpoints must apply @jwt_required() decorator
- Extract current user_id from JWT token using get_jwt_identity()
- Person model already exists from Phase 1

## Testing Checklist
- Create person with all valid fields → 201 success
- Create person with missing field → 400 error
- Create person with invalid region → 400 error
- Create person with duplicate employee_id → 400 error
- Update person own record → 200 success
- Update person not own record → 403 forbidden
- Search exact employee_id → correct results
- Search partial display_name → correct results
- View EO region → only EO persons
- View NAO region → only NAO persons
- View AO region → only AO persons
- Invalid region parameter → 400 error
- No JWT token → 401 unauthorized
- Expired JWT token → 401 unauthorized
