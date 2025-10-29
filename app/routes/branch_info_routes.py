from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.branch_info_model import BranchInfo
from mysql.connector import Error

bp_branch_info = Blueprint('branch_info', __name__)

@bp_branch_info.route('/', methods=['GET'])
def get_all():
    try:
        data = BranchInfo.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_branch_info.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = BranchInfo.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Branch info not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_branch_info.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        required_fields = ['cabang', 'alamat']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        id = BranchInfo.create(data)
        return success_response({"id": id}, "Branch info created successfully")
    except Error as e:
        return error_response(f"Error creating branch info: {e}", 500)

@bp_branch_info.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        required_fields = ['cabang', 'alamat']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        if BranchInfo.update(id, data):
            return success_response(message="Branch info updated successfully")
        return error_response("Branch info not found", 404)
    except Error as e:
        return error_response(f"Error updating branch info: {e}", 500)

@bp_branch_info.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if BranchInfo.delete(id):
            return success_response(message="Branch info deleted successfully")
        return error_response("Branch info not found", 404)
    except Error as e:
        return error_response(f"Error deleting branch info: {e}", 500)