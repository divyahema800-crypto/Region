"""User model for authentication."""
from datetime import datetime
from .db import db

class User(db.Model):
    """User table for authentication."""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship to persons created by this user (using string reference to avoid circular import)
    persons = db.relationship('Person', backref='creator', lazy='dynamic')
    
    def __repr__(self):
        return f'<User {self.email}>'
