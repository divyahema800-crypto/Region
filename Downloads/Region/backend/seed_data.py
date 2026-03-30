"""Seed test data for local development."""
from models import User, db
from auth.password_utils import hash_password


def seed_test_data():
    """Create test user for development/testing."""
    # Check if test user already exists
    test_user = User.query.filter_by(email='test@example.com').first()
    
    if test_user:
        print("Test user already exists")
        return test_user
    
    # Create new test user
    test_user = User(
        email='test@example.com',
        password_hash=hash_password('password123')
    )
    
    db.session.add(test_user)
    db.session.commit()
    
    print(f"✓ Test user created: test@example.com / password123")
    return test_user


if __name__ == '__main__':
    # Run this script to seed test data
    from app import create_app
    app = create_app()
    with app.app_context():
        seed_test_data()
