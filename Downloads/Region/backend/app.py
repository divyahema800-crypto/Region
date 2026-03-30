"""Flask application factory and initialization."""
import os
from flask import Flask, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from models import db, User, Person
from routes.auth_routes import auth_bp
from routes.person_routes import person_bp
from seed_data import seed_test_data

def create_app(config_class=Config):
    """Create and configure Flask application."""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*", "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"], "allow_headers": ["Content-Type", "Authorization"]}})
    jwt = JWTManager(app)
    
    # JWT error handlers
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_data):
        print("[JWT ERROR] Token expired")
        return jsonify({'error': 'Token has expired'}), 401
    
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        print(f"[JWT ERROR] Invalid token: {error}")
        return jsonify({'error': f'Invalid token: {error}'}), 401
    
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        print(f"[JWT ERROR] Missing token: {error}")
        return jsonify({'error': f'Missing authorization token: {error}'}), 401
    
    # Create database tables and seed test data
    with app.app_context():
        db.create_all()
        # Seed test user on startup if not exists
        seed_test_data()
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(person_bp)
    
    # Request logging
    @app.before_request
    def log_request():
        if request.path.startswith('/api'):
            print(f"\n[REQUEST] {request.method} {request.path}")
            print(f"[HEADERS] Content-Type: {request.content_type}")
            auth_header = request.headers.get('Authorization', 'None')
            print(f"[HEADERS] Authorization: {'Present' if auth_header != 'None' else 'MISSING'}")
            if request.method in ['POST', 'PUT']:
                print(f"[HEADERS] Content-Length: {request.content_length}")
                print(f"[HEADERS] All headers: {dict(request.headers)}")
                try:
                    if request.data:
                        print(f"[RAW DATA] {request.data}")
                    data = request.get_json(force=True, silent=True) if request.data else None
                    print(f"[BODY] {data}")
                except Exception as e:
                    print(f"[BODY] Error parsing: {type(e).__name__}: {e}")
                    import traceback
                    traceback.print_exc()
    
    # Register error handlers
    @app.errorhandler(400)
    def bad_request(e):
        return {'error': str(e)}, 400
    
    @app.errorhandler(401)
    def unauthorized(e):
        return {'error': 'Unauthorized'}, 401
    
    @app.errorhandler(404)
    def not_found(e):
        return {'error': 'Not found'}, 404
    
    @app.errorhandler(Exception)
    def handle_generic_exception(e):
        print(f"[ERROR] Unhandled exception: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Server error: {str(e)}'}), 500
    
    @app.errorhandler(422)
    def unprocessable_entity(e):
        print(f"[ERROR] 422 Unprocessable Entity: {e}")
        from flask import jsonify
        return jsonify({'error': f'Invalid request: {str(e)}', 'type': type(e).__name__}), 422
    
    @app.errorhandler(500)
    def internal_error(e):
        print(f"[ERROR] 500 Internal Server Error: {e}")
        return {'error': 'Internal server error'}, 500
    
    # Health check endpoint
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return {'status': 'ok'}, 200
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
