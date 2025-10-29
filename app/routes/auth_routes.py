from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.user_model import User
from mysql.connector import Error
import hashlib
import jwt
import datetime
import uuid

bp_auth = Blueprint('auth', __name__)

SECRET_KEY = "your-secret-key"  # Ganti dengan kunci rahasia yang aman

@bp_auth.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        if not all(key in data for key in ['email', 'password']):
            return error_response("Missing email or password", 400)
        
        user = User.get_by_email(data['email'])
        if not user:
            return error_response("Invalid email or password", 401)
        
        hashed_password = hashlib.md5(data['password'].encode()).hexdigest()
        if user['password'] != hashed_password:
            return error_response("Invalid email or password", 401)
        
        # Generate JWT token
        payload = {
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24),  # Token expires in 24 hours
            'iat': datetime.datetime.utcnow(),
            'sub': {
                'user_id': str(user['id']),
                'unix_id': str(uuid.uuid4()),  # Random unique ID for this session
                'username': user['nama'],
                'email': user['email'],
                'level': user['id_role']  # Assuming id_role maps to level
            }
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')

        return success_response({
            'access_token': token,
            'user': {
                'id': user['id'],
                'nama': user['nama'],
                'email': user['email'],
                'id_role': user['id_role']
            }
        }, "Login successful")
    except Error as e:
        return error_response(f"Error during login: {e}", 500)