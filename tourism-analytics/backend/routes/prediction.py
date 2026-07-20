from flask import Blueprint, jsonify, request
from services.prediction_service import PredictionService

prediction_bp = Blueprint('prediction', __name__)

@prediction_bp.route('/api/prediction', methods=['GET'])
def get_prediction():
    token = request.headers.get('Authorization')
    if token != 'Bearer admin_session_token_xyz':
        return jsonify({'error': 'Unauthorized'}), 401

    result = PredictionService.predict()
    return jsonify(result), 200
