from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.download_magazines_model import DownloadMagazines
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_download_magazines = Blueprint('Download_magazines', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
ALLOWED_FILE_EXTENSIONS = {'pdf'}

def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

@bp_download_magazines.route('/', methods=['GET'])
def get_all():
    try:
        data = DownloadMagazines.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_download_magazines.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = DownloadMagazines.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Magazine not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_download_magazines.route('/', methods=['POST'])
def create():
    try:
        if 'cover_image' not in request.files or 'detail_file' not in request.files or 'title' not in request.form or 'edition' not in request.form:
            return error_response("Missing cover_image, detail_file, title, or edition", 400)
        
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
            'edition': request.form['edition'],
            'description': request.form.get('description'),
            'cover_image_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{cover_filename}",
            'detail_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{detail_filename}",
            'order': request.form.get('order', 0),
            'is_active': request.form.get('is_active', 1)
        }
        
        id = DownloadMagazines.create(data)
        return success_response({"id": id}, "Magazine created successfully")
    except Error as e:
        return error_response(f"Error creating magazine: {e}", 500)

@bp_download_magazines.route('/<id>', methods=['PUT'])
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
        data['edition'] = request.form.get('edition')
        if not all([data['title'], data['edition']]):
            return error_response("Missing title or edition", 400)
        
        data['description'] = request.form.get('description')
        data['order'] = request.form.get('order', 0)
        data['is_active'] = request.form.get('is_active', 1)
        
        if DownloadMagazines.update(id, data):
            return success_response(message="Magazine updated successfully")
        return error_response("Magazine not found", 404)
    except Error as e:
        return error_response(f"Error updating magazine: {e}", 500)

@bp_download_magazines.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if DownloadMagazines.delete(id):
            return success_response(message="Magazine deleted successfully")
        return error_response("Magazine not found", 404)
    except Error as e:
        return error_response(f"Error deleting magazine: {e}", 500)