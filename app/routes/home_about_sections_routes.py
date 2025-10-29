from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.home_about_sections_model import HomeAboutSections
from mysql.connector import Error

# [HAPUS] Impor yang tidak lagi diperlukan untuk upload file
# from werkzeug.utils import secure_filename
# import uuid
# import os

bp_home_about_sections = Blueprint('home_about_sections', __name__)

# [HAPUS] Variabel dan fungsi untuk upload file tidak lagi diperlukan
# UPLOAD_FOLDER = 'uploads'
# ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov'}
# def allowed_file(filename): ...


@bp_home_about_sections.route('/', methods=['GET'])
def get_all():
    try:
        data = HomeAboutSections.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)


@bp_home_about_sections.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = HomeAboutSections.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("About section not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)


# [UBAH] Rute CREATE (POST) untuk menerima application/json
@bp_home_about_sections.route('/', methods=['POST'])
def create():
    try:
        # 1. Dapatkan data JSON dari request
        data = request.get_json()
        if not data:
            return error_response("No JSON data provided", 400)

        # 2. Validasi berdasarkan logika frontend
        if not data.get('title') or not data.get('description') or not data.get('cta_text') or not data.get('cta_url'):
            return error_response("Title, description, CTA text, and CTA URL are required", 400)

        # 3. Siapkan data untuk model (tanpa logika file)
        data_to_create = {
            'title': data.get('title'),
            'description': data.get('description'),
            'cta_text': data.get('cta_text'),
            'cta_url': data.get('cta_url'),
            'video_url': data.get('video_url'),
            'video_caption': data.get('video_caption'),
            'is_active': data.get('is_active', 1)  # Default 1 jika tidak ada
        }
        
        # 4. Simpan ke database
        new_id = HomeAboutSections.create(data_to_create)
        return success_response({"id": new_id}, "About section created successfully")
    
    except Error as e:
        return error_response(f"Error creating about section: {e}", 500)
    except Exception as e:
        # Menangkap error jika JSON tidak valid
        return error_response(f"Invalid request data: {e}", 400)


# [UBAH] Rute UPDATE (PUT) untuk menerima application/json
@bp_home_about_sections.route('/<id>', methods=['PUT'])
def update(id):
    try:
        # 1. Dapatkan data JSON dari request
        data = request.get_json()
        if not data:
            return error_response("No JSON data provided", 400)

        # 2. Validasi berdasarkan logika frontend
        if not data.get('title') or not data.get('description') or not data.get('cta_text') or not data.get('cta_url'):
            return error_response("Title, description, CTA text, and CTA URL are required", 400)
        
        # 3. Data yang akan diupdate adalah dictionary JSON itu sendiri
        # (Pastikan model HomeAboutSections.update(id, data) dapat menangani dictionary)
        if HomeAboutSections.update(id, data):
            return success_response(message="About section updated successfully")
        return error_response("About section not found", 404)
    
    except Error as e:
        return error_response(f"Error updating about section: {e}", 500)
    except Exception as e:
        # Menangkap error jika JSON tidak valid
        return error_response(f"Invalid request data: {e}", 400)


@bp_home_about_sections.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if HomeAboutSections.delete(id):
            return success_response(message="About section deleted successfully")
        return error_response("About section not found", 404)
    except Error as e:
        return error_response(f"Error deleting about section: {e}", 500)