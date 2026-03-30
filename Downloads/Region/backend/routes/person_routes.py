"""Person management routes for CRUD operations and search."""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Person, db

person_bp = Blueprint('persons', __name__, url_prefix='/api/persons')


def validate_person_data(data, is_update=False):
    """Validate person data and return error message if invalid."""
    if not data:
        return "Request body required"
    
    employee_id = data.get('employee_id', '').strip()
    display_name = data.get('display_name', '').strip()
    region = data.get('region', '').strip()
    manager_id = data.get('manager_id', '').strip()
    team = data.get('team', '').strip()
    
    if not employee_id:
        return "Employee ID is required"
    if not display_name:
        return "Display Name is required"
    if not region:
        return "Region is required"
    if not manager_id:
        return "Manager ID is required"
    if not team:
        return "Team is required"
    if region not in ['EO', 'NAO', 'AO']:
        return "Region must be EO, NAO, or AO"
    
    return None


@person_bp.route('', methods=['POST'])
@jwt_required()
def create_person():
    """
    Create a new person record.
    
    Request JSON:
        {
            "employee_id": "EMP001",
            "display_name": "John Doe",
            "region": "EO",
            "manager_id": "MGR001",
            "team": "Backend Team"
        }
    
    Returns:
        201: Created person object
        400: Validation error
        401: Unauthorized
        500: Server error
    """
    print(f"\n[ROUTE] create_person() called")
    try:
        user_id = int(get_jwt_identity())
        print(f"[ROUTE] User ID: {user_id}")
        
        data = request.get_json()
        print(f"[ROUTE] Request data: {data}")
        
        # Validate data
        error = validate_person_data(data)
        if error:
            print(f"[ROUTE] Validation error: {error}")
            return jsonify({'error': error}), 400
        
        employee_id = data.get('employee_id', '').strip()
        display_name = data.get('display_name', '').strip()
        region = data.get('region', '').strip()
        manager_id = data.get('manager_id', '').strip()
        team = data.get('team', '').strip()
        
        # Check if employee_id already exists
        existing = Person.query.filter_by(employee_id=employee_id).first()
        if existing:
            print(f"[ROUTE] Employee ID already exists: {employee_id}")
            return jsonify({'error': 'Employee ID must be unique'}), 400
        
        # Create person
        person = Person(
            employee_id=employee_id,
            display_name=display_name,
            region=region,
            manager_id=manager_id,
            team=team,
            created_by=user_id
        )
        
        db.session.add(person)
        db.session.commit()
        print(f"[ROUTE] Person created successfully: {person.id}")
        
        return jsonify(person.to_dict()), 201
    
    except Exception as e:
        print(f"[ROUTE] Exception: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@person_bp.route('/<int:person_id>', methods=['PUT'])
@jwt_required()
def update_person(person_id):
    """
    Update an existing person record (only creator can update).
    
    Returns:
        200: Updated person object
        400: Validation error
        401: Unauthorized
        403: Forbidden (not creator)
        404: Person not found
        500: Server error
    """
    try:
        user_id = int(get_jwt_identity())
        data = request.get_json()
        
        # Find person
        person = Person.query.get(person_id)
        if not person:
            return jsonify({'error': 'Person not found'}), 404
        
        # Check authorization (only creator can update)
        if person.created_by != user_id:
            return jsonify({'error': 'You can only update your own record'}), 403
        
        # Validate data
        error = validate_person_data(data, is_update=True)
        if error:
            return jsonify({'error': error}), 400
        
        employee_id = data.get('employee_id', '').strip()
        display_name = data.get('display_name', '').strip()
        region = data.get('region', '').strip()
        manager_id = data.get('manager_id', '').strip()
        team = data.get('team', '').strip()
        
        # Check if new employee_id conflicts with another record
        if employee_id != person.employee_id:
            existing = Person.query.filter_by(employee_id=employee_id).first()
            if existing:
                return jsonify({'error': 'Employee ID must be unique'}), 400
        
        # Update fields
        person.employee_id = employee_id
        person.display_name = display_name
        person.region = region
        person.manager_id = manager_id
        person.team = team
        
        db.session.commit()
        
        return jsonify(person.to_dict()), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@person_bp.route('/search', methods=['GET'])
@jwt_required()
def search_persons():
    """
    Search persons by employee_id (exact match) or display_name (partial, case-insensitive).
    
    Query Parameters:
        query: Search string (required)
    
    Returns:
        200: Array of matching persons
        400: Query parameter missing
        401: Unauthorized
        500: Server error
    """
    try:
        query = request.args.get('query', '').strip()
        
        if not query:
            return jsonify({'error': "Query parameter 'query' is required"}), 400
        
        # Exact match on employee_id OR partial match on display_name (case-insensitive)
        persons = Person.query.filter(
            (Person.employee_id == query) |
            (Person.display_name.ilike(f'%{query}%'))
        ).all()
        
        return jsonify([p.to_dict() for p in persons]), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@person_bp.route('/region/<region>', methods=['GET'])
@jwt_required()
def get_persons_by_region(region):
    """
    Get all persons in a specific region.
    
    Path Parameters:
        region: EO, NAO, or AO
    
    Returns:
        200: Array of persons in region
        400: Invalid region
        401: Unauthorized
        500: Server error
    """
    try:
        region = region.upper()
        
        if region not in ['EO', 'NAO', 'AO']:
            return jsonify({'error': 'Invalid region parameter'}), 400
        
        persons = Person.query.filter_by(region=region).all()
        
        return jsonify([p.to_dict() for p in persons]), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@person_bp.route('', methods=['GET'])
@jwt_required()
def get_all_persons():
    """
    Get all persons with optional filtering by region and pagination.
    
    Query Parameters:
        region: Optional filter by region (EO, NAO, AO)
        page: Page number (default 1)
        limit: Records per page (default 100, max 100)
    
    Returns:
        200: Array of persons
        400: Invalid parameters
        401: Unauthorized
        500: Server error
    """
    try:
        # Get query parameters
        region = request.args.get('region', '').upper()
        page = request.args.get('page', 1, type=int)
        limit = request.args.get('limit', 100, type=int)
        
        # Validate limits
        if limit > 100:
            limit = 100
        if page < 1:
            page = 1
        
        # Build query
        query = Person.query
        
        if region:
            if region not in ['EO', 'NAO', 'AO']:
                return jsonify({'error': 'Invalid region parameter'}), 400
            query = query.filter_by(region=region)
        
        # Apply pagination
        persons = query.limit(limit).offset((page - 1) * limit).all()
        
        return jsonify([p.to_dict() for p in persons]), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
