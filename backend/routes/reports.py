from flask import Blueprint, jsonify, request
from models import db
from models.tourist_record import TouristRecord

reports_bp = Blueprint('reports', __name__)

def check_auth():
    token = request.headers.get('Authorization')
    return token == 'Bearer admin_session_token_xyz'

@reports_bp.route('/api/reports/monthly', methods=['GET'])
def monthly_report():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    records = TouristRecord.query.order_by(TouristRecord.year.desc(), TouristRecord.month.desc()).all()
    items = [{
        'period': f"{r.month} {r.year}",
        'visitors': r.visitors,
        'revenue': r.revenue,
        'destination': r.destination,
        'category': r.category
    } for r in records]

    return jsonify({'type': 'monthly', 'items': items}), 200

@reports_bp.route('/api/reports/yearly', methods=['GET'])
def yearly_report():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    records = TouristRecord.query.all()
    yearly = {}
    for r in records:
        key = r.year
        if key not in yearly:
            yearly[key] = {'year': key, 'visitors': 0, 'revenue': 0, 'record_count': 0}
        yearly[key]['visitors'] += r.visitors
        yearly[key]['revenue'] += r.revenue
        yearly[key]['record_count'] += 1

    items = sorted(yearly.values(), key=lambda x: x['year'], reverse=True)
    return jsonify({'type': 'yearly', 'items': items}), 200

@reports_bp.route('/api/reports/destination', methods=['GET'])
def destination_report():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    records = TouristRecord.query.all()
    dest_data = {}
    for r in records:
        if r.destination not in dest_data:
            dest_data[r.destination] = {'destination': r.destination, 'visitors': 0, 'revenue': 0, 'record_count': 0}
        dest_data[r.destination]['visitors'] += r.visitors
        dest_data[r.destination]['revenue'] += r.revenue
        dest_data[r.destination]['record_count'] += 1

    items = sorted(dest_data.values(), key=lambda x: x['revenue'], reverse=True)
    return jsonify({'type': 'destination', 'items': items}), 200
