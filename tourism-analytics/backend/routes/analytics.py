from flask import Blueprint, jsonify, request
from services.analytics_service import AnalyticsService

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/api/analytics', methods=['GET'])
def get_analytics():
    token = request.headers.get('Authorization')
    if token != 'Bearer admin_session_token_xyz':
        return jsonify({'error': 'Unauthorized'}), 401

    stats = AnalyticsService.calculate_analytics()
    return jsonify(stats), 200
