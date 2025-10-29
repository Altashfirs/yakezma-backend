from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.artikel_kategori_model import ArtikelKategori
from mysql.connector import Error

bp_artikel_kategori = Blueprint('Artikel_kategori', __name__)

@bp_artikel_kategori.route('/', methods=['GET'])
def get_all():
    try:
        data = ArtikelKategori.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_kategori.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = ArtikelKategori.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Artikel kategori not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_kategori.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        required_fields = ['nama_kategori', 'jumlah_artikel']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        id = ArtikelKategori.create(data)
        return success_response({"id": id}, "Artikel kategori created successfully")
    except Error as e:
        return error_response(f"Error creating artikel kategori: {e}", 500)

@bp_artikel_kategori.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        required_fields = ['nama_kategori', 'jumlah_artikel']
        if not all(field in data for field in required_fields):
            return error_response("Missing required fields", 400)
        if ArtikelKategori.update(id, data):
            return success_response(message="Artikel kategori updated successfully")
        return error_response("Artikel kategori not found", 404)
    except Error as e:
        return error_response(f"Error updating artikel kategori: {e}", 500)

@bp_artikel_kategori.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if ArtikelKategori.delete(id):
            return success_response(message="Artikel kategori deleted successfully")
        return error_response("Artikel kategori not found", 404)
    except Error as e:
        return error_response(f"Error deleting artikel kategori: {e}", 500)