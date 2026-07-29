import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from models import db, User, TouristRecord

def init_db():
    app = create_app()
    with app.app_context():
        db.create_all()

        # Seed Default Users
        if not User.query.filter_by(email='admin@tourism.com').first():
            admin = User(username='Admin User', email='admin@tourism.com', role='Super Administrator')
            admin.set_password('password123')
            db.session.add(admin)

        if not User.query.filter_by(email='tourist@demo.com').first():
            tourist = User(username='Demo Tourist', email='tourist@demo.com', role='tourist')
            tourist.set_password('demo123')
            db.session.add(tourist)

        # Seed Initial Tourism Records
        if not TouristRecord.query.first():
            records = [
                TouristRecord(destination='Kerala', month='May', year=2026, visitors=11200, revenue=210000.0, category='Leisure', notes='Summer rush peak'),
                TouristRecord(destination='Goa', month='Apr', year=2026, visitors=10000, revenue=190000.0, category='Leisure', notes='Easter break tourist influx'),
                TouristRecord(destination='Manali', month='Mar', year=2026, visitors=9250, revenue=175000.0, category='Cultural', notes='Spring vacation peak'),
                TouristRecord(destination='Jaipur', month='Feb', year=2026, visitors=9438, revenue=178500.0, category='Cultural', notes='Historical site festival peak')
            ]
            db.session.bulk_save_objects(records)

        db.session.commit()
        print("Database initialized and seeded successfully.")

if __name__ == '__main__':
    init_db()
