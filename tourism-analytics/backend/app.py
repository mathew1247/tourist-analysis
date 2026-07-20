from flask import Flask
from flask_cors import CORS
from config import Config
from models import db, User, TourismRecord

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)
    db.init_app(app)

    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.records import records_bp
    from routes.analytics import analytics_bp
    from prediction.prediction_routes import prediction_bp
    from routes.reports import reports_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(records_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(prediction_bp, url_prefix='/api/prediction')
    app.register_blueprint(reports_bp)

    with app.app_context():
        db.create_all()

        if not User.query.filter_by(email='admin@tourism.com').first():
            admin = User(username='Admin User', email='admin@tourism.com', role='Super Administrator')
            admin.set_password('password123')
            db.session.add(admin)

        if not User.query.filter_by(email='tourist@demo.com').first():
            tourist = User(username='Demo Tourist', email='tourist@demo.com', role='tourist')
            tourist.set_password('demo123')
            db.session.add(tourist)

        if not TourismRecord.query.first():
            records = [
                TourismRecord(destination='Kerala', month='May', year=2026, visitors=11200, revenue=210000, category='Leisure', notes='Summer rush peak'),
                TourismRecord(destination='Goa', month='Apr', year=2026, visitors=10000, revenue=190000, category='Leisure', notes='Easter break tourist influx'),
                TourismRecord(destination='Manali', month='Mar', year=2026, visitors=9250, revenue=175000, category='Cultural', notes='Spring vacation peak'),
                TourismRecord(destination='Jaipur', month='Feb', year=2026, visitors=9438, revenue=178500, category='Cultural', notes='Historical site festival peak')
            ]
            db.session.bulk_save_objects(records)

        db.session.commit()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
