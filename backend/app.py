import os
from flask import Flask, render_template, send_from_directory, redirect, url_for
from flask_cors import CORS
from config import Config
from models import db, User, TouristRecord

def create_app():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, 'templates'),
        static_folder=os.path.join(BASE_DIR, 'static')
    )
    app.config.from_object(Config)
    CORS(app)
    db.init_app(app)

    # Register API Blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.records import records_bp
    from routes.analytics import analytics_bp
    from routes.prediction import prediction_bp
    from routes.reports import reports_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(records_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(prediction_bp)
    app.register_blueprint(reports_bp)

    # Page Routes
    @app.route('/')
    def index():
        return render_template('dashboard.html')

    @app.route('/login')
    def login_page():
        return render_template('login.html')

    @app.route('/dashboard')
    def dashboard_page():
        return render_template('dashboard.html')

    @app.route('/records')
    def records_page():
        return render_template('records.html')

    @app.route('/analytics')
    def analytics_page():
        return render_template('analytics.html')

    @app.route('/prediction')
    def prediction_page():
        return render_template('prediction.html')

    @app.route('/reports')
    def reports_page():
        return render_template('reports.html')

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

        if not TouristRecord.query.first():
            records = [
                TouristRecord(destination='Kerala', month='May', year=2026, visitors=11200, revenue=210000.0, category='Leisure', notes='Summer rush peak'),
                TouristRecord(destination='Goa', month='Apr', year=2026, visitors=10000, revenue=190000.0, category='Leisure', notes='Easter break tourist influx'),
                TouristRecord(destination='Manali', month='Mar', year=2026, visitors=9250, revenue=175000.0, category='Cultural', notes='Spring vacation peak'),
                TouristRecord(destination='Jaipur', month='Feb', year=2026, visitors=9438, revenue=178500.0, category='Cultural', notes='Historical site festival peak')
            ]
            db.session.bulk_save_objects(records)

        db.session.commit()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
