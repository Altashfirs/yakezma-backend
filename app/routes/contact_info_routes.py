from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.contact_info_model import ContactInfo
from mysql.connector import Error

bp_contact_info = Blueprint('contact_info', __name__)

@bp_contact_info.route('/', methods=['GET'])
def get_all():
    try:
        data = ContactInfo.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_contact_info.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = ContactInfo.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Contact info not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_contact_info.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        required_fields = ['type']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        id = ContactInfo.create(data)
        return success_response({"id": id}, "Contact info created successfully")
    except Error as e:
        return error_response(f"Error creating contact info: {e}", 500)

@bp_contact_info.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        required_fields = ['type']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        if ContactInfo.update(id, data):
            return success_response(message="Contact info updated successfully")
        return error_response("Contact info not found", 404)
    except Error as e:
        return error_response(f"Error updating contact info: {e}", 500)

@bp_contact_info.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if ContactInfo.delete(id):
            return success_response(message="Contact info deleted successfully")
        return error_response("Contact info not found", 404)
    except Error as e:
        return error_response(f"Error deleting contact info: {e}", 500)