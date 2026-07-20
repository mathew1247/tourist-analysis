from flask import Blueprint, request, jsonify
from models import db
from models.user import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password') or not data.get('username'):
        return jsonify({'error': 'Username, email, and password are required'}), 400
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 409
    user = User(username=data['username'], email=data['email'], role='tourist')
    user.set_password(data['password'])
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

@auth_bp.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or 'email' not in data or 'password' not in data:
        return jsonify({'error': 'Missing email or password'}), 400

    user = User.query.filter_by(email=data['email']).first()
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Invalid credentials'}), 401

    token = "admin_session_token_xyz" if user.role in ('Super Administrator', 'Admin') else "tourist_session_token_xyz"

    return jsonify({
        'token': token,
        'user': user.to_dict()
    }), 200

@auth_bp.route('/api/logout', methods=['POST'])
def logout():
    return jsonify({'message': 'Logged out successfully'}), 200

@auth_bp.route('/api/profile', methods=['GET'])
def profile():
    token = request.headers.get('Authorization')
    if token not in ('Bearer admin_session_token_xyz', 'Bearer tourist_session_token_xyz'):
        return jsonify({'error': 'Unauthorized'}), 401

    email = 'admin@tourism.com' if 'admin' in token else 'tourist@demo.com'
    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({'error': 'User not found'}), 404

    return jsonify(user.to_dict()), 200
