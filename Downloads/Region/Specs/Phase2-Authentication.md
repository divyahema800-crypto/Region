# Phase 2: Authentication System Implementation Specification

## Objective
Implement login authentication with JWT token generation and password hashing.

## Requirements

### 1. Password Hashing Utility (`backend/auth/password_utils.py`)
- Function `hash_password(password: str) -> str`: Hash plain text password using bcrypt
- Function `verify_password(password: str, password_hash: str) -> bool`: Verify plain text password against stored hash
- Ensure passwords are never stored in plain text

### 2. Login Endpoint (`backend/routes/auth_routes.py`)
- **Route**: `POST /api/auth/login`
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "password123"
  }
  ```
- **Success Response (200)**:
  ```json
  {
    "access_token": "eyJhbGc...",
    "user_id": 1,
    "email": "user@example.com",
    "expires_in": 86400
  }
  ```
- **Error Responses**:
  - 400: Missing email or password field
  - 401: Invalid credentials (email not found or password incorrect)
  - 500: Database or server error
- **Logic**:
  1. Validate request contains email and password
  2. Query User table for email
  3. If not found, return 401 "Invalid email or password"
  4. If found, verify password using bcrypt
  5. If password mismatch, return 401 "Invalid email or password"
  6. If password matches, generate JWT access token
  7. Return token with user_id and 24-hour expiration

### 3. JWT Middleware (`backend/auth/jwt_middleware.py`)
- Apply `@jwt_required()` decorator to all protected endpoints
- Middleware automatically extracts `user_id` from JWT token
- Reject requests without valid token with 401 "Unauthorized"

### 4. Seed function for testing (`backend/seed_data.py`)
- Create test user with email `test@example.com` and password `password123`
- Hash password before storing in database
- Function signature: `def seed_test_data()`

## Database Constraints
- User email must be unique
- Password must be stored as bcrypt hash
- No plain text passwords in database

## Error Messages
- "Email is required" - if email field missing
- "Password is required" - if password field missing
- "Invalid email or password" - if email not found or password incorrect (do not specify which)

## Integration Notes
- Phase 2 depends on Phase 1 (User model must exist)
- Phase 3 (Person APIs) will use the JWT middleware from Phase 2
- No database migrations needed; app.py already initializes tables

## Testing Checklist
- Valid credentials: login with test@example.com / password123 → receive token
- Invalid email: login with nonexistent@example.com → 401 error
- Invalid password: login with test@example.com / wrongpassword → 401 error
- Missing email: login without email field → 400 error
- Missing password: login without password field → 400 error
- Token validation: protected endpoints reject requests without token
- Token validity: tokens expire after 24 hours

## Notes
- Use bcrypt with default rounds (12) for password hashing
- JWT secret key is in config.py (JWT_SECRET_KEY)
- Token expiration is 24 hours (JWT_ACCESS_TOKEN_EXPIRES in config)
- All error responses should return JSON with "error" key
