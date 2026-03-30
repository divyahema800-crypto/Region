# Quick Start Guide

## Prerequisites
- Python 3.9+
- Node.js 16+
- npm or yarn

## Backend Setup (Terminal 1)

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start Flask server**
   ```bash
   python app.py
   ```
   
   > The backend will:
   > - Create SQLite database: `backend/region_directory.db`
   > - Create test user: `test@example.com` / `password123`
   > - Start server at `http://localhost:5000`

4. **(Optional) Seed sample data**
   ```bash
   python seed_initial_data.py
   ```
   This adds sample persons to the database for testing.

## Frontend Setup (Terminal 2)

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install Node dependencies**
   ```bash
   npm install
   ```

3. **Start React development server**
   ```bash
   npm start
   ```
   
   > Frontend will open at `http://localhost:3000`

## Test the Application

1. **Login Page**: You should see the login page
2. **Test Credentials**: 
   - Email: `test@example.com`
   - Password: `password123`
3. **Dashboard**: After login, you'll see 3 region cards (EO, NAO, AO)
4. **Try These Actions**:
   - Click "Add" on a region card to add a person
   - Click "View" to see people in that region
   - Use the search bar to find people by ID or name

## API Endpoints (for manual testing with curl)

```bash
# Health check
curl http://localhost:5000/api/health

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Get all persons (requires token)
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:5000/api/persons

# Search persons
curl -H "Authorization: Bearer YOUR_TOKEN" \
  "http://localhost:5000/api/persons/search?query=EMP001"

# Get persons by region
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:5000/api/persons/region/EO
```

## Troubleshooting

### Backend won't start
- **Error**: `Address already in use`
  - Change port in `backend/app.py`: `app.run(port=5001)`

- **Error**: `Module not found`
  - Ensure you activated virtual environment and ran `pip install -r requirements.txt`

### Frontend won't connect to backend
- **Error**: `CORS error`
  - Ensure backend is running on `http://localhost:5000`
  - Check that CORS is enabled in `backend/app.py`

- **Error**: `401 Unauthorized`
  - Clear localStorage: `localStorage.clear()` in browser console
  - Try logging in again with correct credentials

### Database issues
- **To reset database**: Delete `backend/region_directory.db` and restart backend
- **To reseed data**: Run `python seed_initial_data.py` from backend directory

## Production Build

### Build Frontend
```bash
cd frontend
npm run build
```

This creates optimized production build in `frontend/build/`

### Deploy Backend
For production deployment:
1. Change `debug=False` in `backend/app.py`
2. Use environment variable for `JWT_SECRET_KEY`
3. Upgrade to PostgreSQL instead of SQLite
4. Configure CORS for production domain
5. Set up HTTPS

## Next Steps
- Read [README.md](../README.md) for full documentation
- Read [Specs](../Specs/) folder for detailed specifications
- Read [Phase5-Integration.md](../Specs/Phase5-Integration.md) for testing checklist
