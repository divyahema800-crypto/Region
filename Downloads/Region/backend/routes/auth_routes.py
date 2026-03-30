"""Authentication routes for login."""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from datetime import timedelta
from models.user import User, db
from auth.password_utils import hash_password, verify_password

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Login endpoint to authenticate user and return JWT token.
    
    Request JSON:
        {
            "email": "user@example.com",
            "password": "password123"
        }
    
    Returns:
        200: {
            "access_token": "eyJhbGc...",
            "user_id": 1,
            "email": "user@example.com",
            "expires_in": 86400
        }
        400: {"error": "Email is required"} or {"error": "Password is required"}
        401: {"error": "Invalid email or password"}
        500: {"error": description}
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({'error': 'Request body required'}), 400
        
        email = data.get('email', '').strip()
        password = data.get('password', '')
        
        if not email:
            return jsonify({'error': 'Email is required'}), 400
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        # Query user by email
        user = User.query.filter_by(email=email).first()
        
        # Check if user exists and password is correct
        if not user or not verify_password(password, user.password_hash):
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Generate JWT token with 24 hour expiration
        access_token = create_access_token(
            identity=str(user.id),
            expires_delta=timedelta(hours=24)
        )
        
        return jsonify({
            'access_token': access_token,
            'user_id': user.id,
            'email': user.email,
            'expires_in': 86400  # 24 hours in seconds
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
