"""
Test data seeding script for initial setup.
Run this after setting up the backend.
"""

from app import create_app
from models.user import db, User
from models.person import Person
from auth.password_utils import hash_password


def seed_initial_data():
    """Seed test data for development."""
    app = create_app()
    
    with app.app_context():
        # Clear existing data (optional, comment out if you want to preserve)
        # db.drop_all()
        # db.create_all()
        
        # Check if test user already exists
        test_user = User.query.filter_by(email='test@example.com').first()
        
        if not test_user:
            test_user = User(
                email='test@example.com',
                password_hash=hash_password('password123')
            )
            db.session.add(test_user)
            db.session.commit()
            print("✓ Test user created: test@example.com / password123")
        
        # Add sample persons
        sample_persons = [
            {
                'employee_id': 'EMP001',
                'display_name': 'John Doe',
                'region': 'EO',
                'manager_id': 'MGR001',
                'team': 'Backend Team',
            },
            {
                'employee_id': 'EMP002',
                'display_name': 'Jane Smith',
                'region': 'NAO',
                'manager_id': 'MGR002',
                'team': 'Frontend Team',
            },
            {
                'employee_id': 'EMP003',
                'display_name': 'Bob Johnson',
                'region': 'AO',
                'manager_id': 'MGR003',
                'team': 'DevOps Team',
            },
        ]
        
        for person_data in sample_persons:
            existing = Person.query.filter_by(
                employee_id=person_data['employee_id']
            ).first()
            
            if not existing:
                person = Person(
                    employee_id=person_data['employee_id'],
                    display_name=person_data['display_name'],
                    region=person_data['region'],
                    manager_id=person_data['manager_id'],
                    team=person_data['team'],
                    created_by=test_user.id
                )
                db.session.add(person)
                print(f"✓ Added person: {person_data['employee_id']} - {person_data['display_name']}")
        
        db.session.commit()
        print("\n✓ Database seeding completed!")


if __name__ == '__main__':
    seed_initial_data()
