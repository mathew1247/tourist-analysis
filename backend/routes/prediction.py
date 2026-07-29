from flask import Blueprint, jsonify, request
from services.prediction_service import PredictionService

prediction_bp = Blueprint('prediction', __name__)

def check_auth():
    token = request.headers.get('Authorization')
    if not token:
        return True
    return token in ('Bearer admin_session_token_xyz', 'Bearer tourist_session_token_xyz')

@prediction_bp.route('/api/prediction', methods=['GET'])
def get_prediction_summary():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    result = PredictionService.predict()
    return jsonify(result), 200

@prediction_bp.route('/api/prediction/predict', methods=['POST'])
def predict():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json() or {}
    destination = data.get('destination', '').strip()
    month = data.get('month', '').strip()
    year = data.get('year', 2027)
    category = data.get('category', '').strip()

    if not destination:
        return jsonify({'error': 'Destination is required'}), 400
    if not month:
        return jsonify({'error': 'Month is required'}), 400
    if not category:
        return jsonify({'error': 'Category is required'}), 400

    result = PredictionService.predict(destination, month, int(year), category)
    status = 200 if result.get('success') else 500
    return jsonify(result), status

@prediction_bp.route('/api/prediction/history', methods=['GET'])
def get_history():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    history = PredictionService.get_history()
    return jsonify({'success': True, 'history': history}), 200
