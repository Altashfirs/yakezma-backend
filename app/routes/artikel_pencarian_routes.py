from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.artikel_pencarian_model import ArtikelPencarian
from mysql.connector import Error

bp_artikel_pencarian = Blueprint('Artikel_pencarian', __name__)

@bp_artikel_pencarian.route('/', methods=['GET'])
def get_all():
    try:
        data = ArtikelPencarian.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_pencarian.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = ArtikelPencarian.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Artikel pencarian not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_pencarian.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        required_fields = ['keyword', 'jumlah_hasil']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        id = ArtikelPencarian.create(data)
        return success_response({"id": id}, "Artikel pencarian created successfully")
    except Error as e:
        return error_response(f"Error creating artikel pencarian: {e}", 500)

@bp_artikel_pencarian.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        required_fields = ['keyword', 'jumlah_hasil']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        if ArtikelPencarian.update(id, data):
            return success_response(message="Artikel pencarian updated successfully")
        return error_response("Artikel pencarian not found", 404)
    except Error as e:
        return error_response(f"Error updating artikel pencarian: {e}", 500)

@bp_artikel_pencarian.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if ArtikelPencarian.delete(id):
            return success_response(message="Artikel pencarian deleted successfully")
        return error_response("Artikel pencarian not found", 404)
    except Error as e:
        return error_response(f"Error deleting artikel pencarian: {e}", 500)