from flask import Blueprint, request, current_app
from app.utils.response import success_response, error_response
from app.models.user_model import User
from app.utils.db import get_db_connection
from mysql.connector import Error
import hashlib

bp_user = Blueprint('user', __name__)

@bp_user.route('/', methods=['GET'])
def get_all():
    try:
        data = User.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching users: {e}", 500)

@bp_user.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    try:
        data = User.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("User not found", 404)
    except Error as e:
        return error_response(f"Error fetching user: {e}", 500)

@bp_user.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        if not all(key in data for key in ['id_role', 'nama', 'email', 'password', 'hp', 'alamat']):
            return error_response("Missing required fields", 400)
        
        if User.get_by_email(data['email']):
            return error_response("Email already exists", 400)
        
        id = User.create(data)
        return success_response({"id": id}, "User created successfully")
    except Error as e:
        return error_response(f"Error creating user: {e}", 500)

@bp_user.route('/<int:id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        if not all(key in data for key in ['id_role', 'nama', 'email', 'hp', 'alamat']):
            return error_response("Missing required fields", 400)
        
        if User.get_by_id(id):
            if User.update(id, data):
                return success_response(message="User updated successfully")
            return error_response("Failed to update user", 500)
        return error_response("User not found", 404)
    except Error as e:
        return error_response(f"Error updating user: {e}", 500)

@bp_user.route('/<int:id>/password', methods=['PUT'])
def update_password(id):
    try:
        data = request.get_json()
        if 'password' not in data:
            return error_response("Missing password", 400)
        
        if User.get_by_id(id):
            if User.update_password(id, data['password']):
                return success_response(message="Password updated successfully")
            return error_response("Failed to update password", 500)
        return error_response("User not found", 404)
    except Error as e:
        return error_response(f"Error updating password: {e}", 500)

@bp_user.route('/<int:id>', methods=['DELETE'])
def delete(id):
    try:
        if User.delete(id):
            return success_response(message="User deleted successfully")
        return error_response("User not found", 404)
    except Error as e:
        return error_response(f"Error deleting user: {e}", 500)

@bp_user.route('/test-db', methods=['GET'])
def test_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return success_response({"result": result}, "Database connection successful")
    except Exception as e:
        current_app.logger.error(f"Database test failed: {e}")
        return error_response(f"Database test failed: {e}", 500)