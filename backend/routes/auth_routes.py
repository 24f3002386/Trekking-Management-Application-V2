from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db
from models import User
from utils import current_user

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['POST'])
def register():
    """Only users (trekkers) can register themselves."""
    data = request.get_json()
    if not data.get('name') or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Name, email and password are required'}), 400
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email is already registered'}), 400

    user = User(name=data['name'], email=data['email'], contact=data.get('contact'),
                password_hash=generate_password_hash(data['password']), role='user')
    db.session.add(user)
    db.session.commit()
    return jsonify({'message': 'Registered successfully. Please login.'}), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login for admin, staff and users."""
    data = request.get_json()
    user = User.query.filter_by(email=data.get('email')).first()
    if not user or not check_password_hash(user.password_hash, data.get('password', '')):
        return jsonify({'error': 'Invalid email or password'}), 401
    if user.status == 'blacklisted':
        return jsonify({'error': 'Your account is blacklisted'}), 403

    token = create_access_token(identity=str(user.id))
    return jsonify({'token': token, 'user': user.to_dict()})


@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    return jsonify(current_user().to_dict())


@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    data = request.get_json()
    user = current_user()
    user.name = data.get('name', user.name)
    user.contact = data.get('contact', user.contact)
    db.session.commit()
    return jsonify({'message': 'Profile updated', 'user': user.to_dict()})
