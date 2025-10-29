from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.download_zakat_guides_model import DownloadZakatGuides
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_download_zakat_guides = Blueprint('Download_zakat_guides', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
ALLOWED_FILE_EXTENSIONS = {'pdf'}

def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

@bp_download_zakat_guides.route('/', methods=['GET'])
def get_all():
    try:
        data = DownloadZakatGuides.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_download_zakat_guides.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = DownloadZakatGuides.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Zakat guide not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_download_zakat_guides.route('/', methods=['POST'])
def create():
    try:
        if 'cover_image' not in request.files or 'detail_file' not in request.files or 'title' not in request.form:
            return error_response("Missing cover_image, detail_file, or title", 400)
        
        cover_image = request.files['cover_image']
        detail_file = request.files['detail_file']
        title = request.form['title']
        
        if cover_image.filename == '' or detail_file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(cover_image.filename, ALLOWED_IMAGE_EXTENSIONS):
            return error_response("Invalid cover image extension", 400)
        if not allowed_file(detail_file.filename, ALLOWED_FILE_EXTENSIONS):
            return error_response("Invalid detail file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        cover_filename = secure_filename(title) + '-' + random_id + '.' + cover_image.filename.rsplit('.', 1)[1].lower()
        detail_filename = secure_filename(title) + '-' + random_id + '.' + detail_file.filename.rsplit('.', 1)[1].lower()
        cover_path = os.path.join(UPLOAD_FOLDER, cover_filename)
        detail_path = os.path.join(UPLOAD_FOLDER, detail_filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        cover_image.save(cover_path)
        detail_file.save(detail_path)
        
        data = {
            'title': title,
            'description': request.form.get('description'),
            'cover_image_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{cover_filename}",
            'detail_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{detail_filename}",
            'order': request.form.get('order', 0),
            'is_active': request.form.get('is_active', 1)
        }
        
        id = DownloadZakatGuides.create(data)
        return success_response({"id": id}, "Zakat guide created successfully")
    except Error as e:
        return error_response(f"Error creating zakat guide: {e}", 500)

@bp_download_zakat_guides.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = {}
        if 'cover_image' in request.files:
            cover_image = request.files['cover_image']
            if cover_image.filename and allowed_file(cover_image.filename, ALLOWED_IMAGE_EXTENSIONS):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('title', '')) + '-' + random_id + '.' + cover_image.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                cover_image.save(file_path)
                data['cover_image_url'] = f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}"
        
        if 'detail_file' in request.files:
            detail_file = request.files['detail_file']
            if detail_file.filename and allowed_file(detail_file.filename, ALLOWED_FILE_EXTENSIONS):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('title', '')) + '-' + random_id + '.' + detail_file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                detail_file.save(file_path)
                data['detail_url'] = f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}"
        
        data['title'] = request.form.get('title')
        if not data['title']:
            return error_response("Missing title", 400)
        
        data['description'] = request.form.get('description')
        data['order'] = request.form.get('order', 0)
        data['is_active'] = request.form.get('is_active', 1)
        
        if DownloadZakatGuides.update(id, data):
            return success_response(message="Zakat guide updated successfully")
        return error_response("Zakat guide not found", 404)
    except Error as e:
        return error_response(f"Error updating zakat guide: {e}", 500)

@bp_download_zakat_guides.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if DownloadZakatGuides.delete(id):
            return success_response(message="Zakat guide deleted successfully")
        return error_response("Zakat guide not found", 404)
    except Error as e:
        return error_response(f"Error deleting zakat guide: {e}", 500)