from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.download_annual_reports_model import DownloadAnnualReports
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_download_annual_reports = Blueprint('Download_annual_reports', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
ALLOWED_FILE_EXTENSIONS = {'pdf'}

def allowed_file(filename, allowed_extensions):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

@bp_download_annual_reports.route('/', methods=['GET'])
def get_all():
    try:
        data = DownloadAnnualReports.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_download_annual_reports.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = DownloadAnnualReports.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Annual report not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_download_annual_reports.route('/', methods=['POST'])
def create():
    try:
        if 'cover_image' not in request.files or 'file' not in request.files or 'title' not in request.form or 'year' not in request.form:
            return error_response("Missing cover_image, file, title, or year", 400)
        
        cover_image = request.files['cover_image']
        file = request.files['file']
        title = request.form['title']
        
        if cover_image.filename == '' or file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(cover_image.filename, ALLOWED_IMAGE_EXTENSIONS):
            return error_response("Invalid cover image extension", 400)
        if not allowed_file(file.filename, ALLOWED_FILE_EXTENSIONS):
            return error_response("Invalid file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        cover_filename = secure_filename(title) + '-' + random_id + '.' + cover_image.filename.rsplit('.', 1)[1].lower()
        file_filename = secure_filename(title) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
        cover_path = os.path.join(UPLOAD_FOLDER, cover_filename)
        file_path = os.path.join(UPLOAD_FOLDER, file_filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        cover_image.save(cover_path)
        file.save(file_path)
        
        data = {
            'title': title,
            'description': request.form.get('description'),
            'year': request.form['year'],
            'cover_image_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{cover_filename}",
            'file_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{file_filename}",
            'order': request.form.get('order', 0),
            'is_active': request.form.get('is_active', 1)
        }
        
        id = DownloadAnnualReports.create(data)
        return success_response({"id": id}, "Annual report created successfully")
    except Error as e:
        return error_response(f"Error creating annual report: {e}", 500)

@bp_download_annual_reports.route('/<id>', methods=['PUT'])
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
        
        if 'file' in request.files:
            file = request.files['file']
            if file.filename and allowed_file(file.filename, ALLOWED_FILE_EXTENSIONS):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('title', '')) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                file.save(file_path)
                data['file_url'] = f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}"
        
        data['title'] = request.form.get('title')
        data['year'] = request.form.get('year')
        if not all([data['title'], data['year']]):
            return error_response("Missing title or year", 400)
        
        data['description'] = request.form.get('description')
        data['order'] = request.form.get('order', 0)
        data['is_active'] = request.form.get('is_active', 1)
        
        if DownloadAnnualReports.update(id, data):
            return success_response(message="Annual report updated successfully")
        return error_response("Annual report not found", 404)
    except Error as e:
        return error_response(f"Error updating annual report: {e}", 500)

@bp_download_annual_reports.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if DownloadAnnualReports.delete(id):
            return success_response(message="Annual report deleted successfully")
        return error_response("Annual report not found", 404)
    except Error as e:
        return error_response(f"Error deleting annual report: {e}", 500)