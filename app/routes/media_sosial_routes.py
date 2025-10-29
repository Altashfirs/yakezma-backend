from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.media_sosial_model import MediaSosial
from mysql.connector import Error

bp_media_sosial = Blueprint('media_sosial', __name__)

@bp_media_sosial.route('/', methods=['GET'])
def get_all():
    try:
        data = MediaSosial.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_media_sosial.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = MediaSosial.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Media sosial not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_media_sosial.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        required_fields = ['platform', 'link']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        id = MediaSosial.create(data)
        return success_response({"id": id}, "Media sosial created successfully")
    except Error as e:
        return error_response(f"Error creating media sosial: {e}", 500)

@bp_media_sosial.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        required_fields = ['platform', 'link']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        if MediaSosial.update(id, data):
            return success_response(message="Media sosial updated successfully")
        return error_response("Media sosial not found", 404)
    except Error as e:
        return error_response(f"Error updating media sosial: {e}", 500)

@bp_media_sosial.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if MediaSosial.delete(id):
            return success_response(message="Media sosial deleted successfully")
        return error_response("Media sosial not found", 404)
    except Error as e:
        return error_response(f"Error deleting media sosial: {e}", 500)