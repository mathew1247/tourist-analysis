from flask import Blueprint, jsonify, request
from models import db
from models.tourism_record import TourismRecord

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    token = request.headers.get('Authorization')
    if token != 'Bearer admin_session_token_xyz':
        return jsonify({'error': 'Unauthorized'}), 401

    records = TourismRecord.query.all()
    count = len(records)

    if count == 0:
        return jsonify({
            'totalVisitors': 0,
            'totalRevenue': 0,
            'averageVisitors': 0,
            'averageRevenue': 0,
            'growth': 0
        }), 200

    total_visitors = sum(r.visitors for r in records)
    total_revenue = sum(r.revenue for r in records)
    avg_visitors = round(total_visitors / count, 1)
    avg_revenue = round(total_revenue / count, 2)

    growth = 0
    if count >= 2:
        sorted_rec = sorted(records, key=lambda x: (x.year, x.month))
        last = sorted_rec[-1]
        prev = sorted_rec[-2]
        if prev.visitors > 0:
            growth = round(((last.visitors - prev.visitors) / prev.visitors) * 100, 1)

    return jsonify({
        'totalVisitors': total_visitors,
        'totalRevenue': total_revenue,
        'averageVisitors': avg_visitors,
        'averageRevenue': avg_revenue,
        'growth': growth
    }), 200
