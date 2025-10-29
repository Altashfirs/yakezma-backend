from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.role_model import Role
from mysql.connector import Error

bp_role = Blueprint('role', __name__)

@bp_role.route('/', methods=['GET'])
def get_all():
    try:
        data = Role.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_role.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = Role.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Role not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_role.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        required_fields = ['name']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        id = Role.create(data)
        return success_response({"id": id}, "Role created successfully")
    except Error as e:
        return error_response(f"Error creating role: {e}", 500)

@bp_role.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        required_fields = ['name']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        if Role.update(id, data):
            return success_response(message="Role updated successfully")
        return error_response("Role not found", 404)
    except Error as e:
        return error_response(f"Error updating role: {e}", 500)

@bp_role.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if Role.delete(id):
            return success_response(message="Role deleted successfully")
        return error_response("Role not found", 404)
    except Error as e:
        return error_response(f"Error deleting role: {e}", 500)