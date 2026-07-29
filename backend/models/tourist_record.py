from models import db
from datetime import datetime

class TouristRecord(db.Model):
    __tablename__ = 'tourism_records'
    id = db.Column(db.Integer, primary_key=True)
    destination = db.Column(db.String(100), nullable=False)
    month = db.Column(db.String(20), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    visitors = db.Column(db.Integer, nullable=False)
    revenue = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(80), nullable=False)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'destination': self.destination,
            'month': self.month,
            'year': self.year,
            'visitors': self.visitors,
            'revenue': self.revenue,
            'category': self.category,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

# Alias for backwards compatibility
TourismRecord = TouristRecord
