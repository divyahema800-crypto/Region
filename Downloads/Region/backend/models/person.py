"""Person model for region directory."""
from datetime import datetime
from enum import Enum
from .db import db

class RegionEnum(str, Enum):
    """Enum for valid regions."""
    EO = "EO"
    NAO = "NAO"
    AO = "AO"

class Person(db.Model):
    """Person table for region directory."""
    __tablename__ = 'persons'
    
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.String(50), unique=True, nullable=False, index=True)
    display_name = db.Column(db.String(120), nullable=False)
    region = db.Column(db.String(10), nullable=False)  # EO, NAO, AO
    manager_id = db.Column(db.String(50), nullable=False)
    team = db.Column(db.String(100), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f'<Person {self.employee_id} - {self.display_name}>'
    
    def to_dict(self):
        """Convert person to dictionary."""
        return {
            'id': self.id,
            'employee_id': self.employee_id,
            'display_name': self.display_name,
            'region': self.region,
            'manager_id': self.manager_id,
            'team': self.team,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
