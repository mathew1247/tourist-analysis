from models import db
from datetime import datetime

class PredictionHistory(db.Model):
    __tablename__ = 'prediction_history'
    id = db.Column(db.Integer, primary_key=True)
    destination = db.Column(db.String(100), nullable=False)
    month = db.Column(db.String(20), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    predicted_visitors = db.Column(db.Integer, nullable=False)
    predicted_revenue = db.Column(db.Float, nullable=False)
    growth = db.Column(db.Float, nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'destination': self.destination,
            'month': self.month,
            'year': self.year,
            'predicted_visitors': self.predicted_visitors,
            'predicted_revenue': self.predicted_revenue,
            'growth': self.growth,
            'confidence': self.confidence,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
