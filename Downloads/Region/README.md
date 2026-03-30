# Region Directory Web App

A secured internal web application for managing employee region assignments (EO/NAO/AO).

## Features

- **Secured Login**: JWT-based authentication
- **Dashboard**: Regional cards with add/view capabilities
- **Person Management**: Add, search, and view people by region
- **Self-Service**: Employees can register and update their own details
- **Global Search**: Search by Employee ID or Name

## Tech Stack

- **Backend**: Python Flask with SQLAlchemy ORM
- **Frontend**: React with TypeScript
- **Database**: SQLite
- **Authentication**: JWT (JSON Web Tokens)

## Project Structure

```
region-app/
├── backend/
│   ├── app.py                 # Flask application factory
│   ├── config.py              # Configuration
│   ├── models/                # SQLAlchemy ORM models
│   │   ├── user.py
│   │   └── person.py
│   ├── auth/                  # Authentication utilities
│   ├── routes/                # API routes/endpoints
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── hooks/             # Custom React hooks
│   │   ├── services/          # API service layer
│   │   └── App.tsx            # Main app component
│   └── package.json           # Node dependencies
└── README.md                  # This file
```

## Setup & Running Locally

### Prerequisites

- Python 3.9+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Install Python dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. Run Flask application:
   ```bash
   python app.py
   ```
   Backend will run on `http://localhost:5000`

### Frontend Setup

1. Install Node dependencies:
   ```bash
   cd frontend
   npm install
   ```

2. Start React development server:
   ```bash
   npm start
   ```
   Frontend will run on `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/login` - Login with email and password

### Person Management
- `POST /api/persons` - Create new person record
- `PUT /api/persons/{id}` - Update person record
- `GET /api/persons` - Get all persons
- `GET /api/persons/search?query={query}` - Search persons
- `GET /api/persons/region/{region}` - Get persons by region (EO/NAO/AO)

## Data Model

### User
- `id` - Primary key
- `email` - Unique identifier for login
- `password_hash` - Hashed password
- `created_at` - Creation timestamp

### Person
- `id` - Primary key
- `employee_id` - Unique employee identifier
- `display_name` - Employee name
- `region` - One of: EO, NAO, AO
- `manager_id` - Manager's ID
- `team` - Team name
- `created_by` - User ID who created this record
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

## Implementation Notes

- All code must be generated using GitHub Copilot from specifications
- Changes must be made by updating specification files and regenerating
- No manual code edits allowed per constitution
- Login is required before accessing any data
- Users can create and update their own person records
- All authenticated users can search and view records

## Testing

Run the application locally and test:
1. Login flow (unauthenticated → login → dashboard)
2. Add person (with validation)
3. Search functionality (exact and partial matches)
4. View by region (EO/NAO/AO filtering)
5. Error handling (duplicate EmployeeId, missing fields)

## Future Enhancements

- Upgrade to PostgreSQL for production
- Add pagination for large datasets
- Enable OAuth 2.0 / SSO integration
- Add audit logging
- Implement role-based access control (RBAC)
