from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.program_yakesma_model import ProgramYakesma
from mysql.connector import Error

bp_program_yakesma = Blueprint('Program_yakesma', __name__)

@bp_program_yakesma.route('/', methods=['GET'])
def get_all():
    try:
        data = ProgramYakesma.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_program_yakesma.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = ProgramYakesma.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Program yakesma not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_program_yakesma.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        required_fields = ['nama_program']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        id = ProgramYakesma.create(data)
        return success_response({"id": id}, "Program yakesma created successfully")
    except Error as e:
        return error_response(f"Error creating program yakesma: {e}", 500)

@bp_program_yakesma.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        required_fields = ['nama_program']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        if ProgramYakesma.update(id, data):
            return success_response(message="Program yakesma updated successfully")
        return error_response("Program yakesma not found", 404)
    except Error as e:
        return error_response(f"Error updating program yakesma: {e}", 500)

@bp_program_yakesma.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if ProgramYakesma.delete(id):
            return success_response(message="Program yakesma deleted successfully")
        return error_response("Program yakesma not found", 404)
    except Error as e:
        return error_response(f"Error deleting program yakesma: {e}", 500)