from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.banner_model import Banner
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_banner = Blueprint('banner', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_banner.route('/', methods=['GET'])
def get_all():
    try:
        data = Banner.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching banners: {e}", 500)

@bp_banner.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = Banner.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Banner not found", 404)
    except Error as e:
        return error_response(f"Error fetching banner: {e}", 500)

@bp_banner.route('/', methods=['POST'])
def create():
    try:
        if 'gambar' not in request.files or 'judul' not in request.form:
            return error_response("Missing image file or judul", 400)
        
        file = request.files['gambar']
        judul = request.form['judul']
        
        if file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(file.filename):
            return error_response("Invalid file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        filename = secure_filename(judul) + '_' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)
        
        data = {
            'judul': judul,
            'alias': secure_filename(judul) + '_' + random_id,
            'deskripsi': request.form.get('deskripsi'),
            'url': f"https://api-yakezma.bizpro.my.id/public/uploads/banner/{filename}",
            'gambar': filename,
            'status': request.form.get('status', 'aktif'),
            'created_by': request.form.get('created_by', 'Admin Yakesma'),
            'updated_by': request.form.get('updated_by', 'Admin Yakesma')
        }
        
        id = Banner.create(data)
        return success_response({"id": id}, "Banner created successfully")
    except Error as e:
        return error_response(f"Error creating banner: {e}", 500)

@bp_banner.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = {}
        if 'gambar' in request.files:
            file = request.files['gambar']
            if file.filename and allowed_file(file.filename):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('judul', '')) + '_' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                file.save(file_path)
                data['gambar'] = filename
                data['url'] = f"https://api-yakezma.bizpro.my.id/public/uploads/banner/{filename}"
        
        data['judul'] = request.form.get('judul')
        if not data['judul']:
            return error_response("Missing judul", 400)
        
        data['alias'] = secure_filename(data['judul']) + '_' + str(uuid.uuid4())[:8]
        data['deskripsi'] = request.form.get('deskripsi')
        data['status'] = request.form.get('status', 'aktif')
        data['updated_by'] = request.form.get('updated_by', 'Admin Yakesma')
        
        if Banner.update(id, data):
            return success_response(message="Banner updated successfully")
        return error_response("Banner not found", 404)
    except Error as e:
        return error_response(f"Error updating banner: {e}", 500)

@bp_banner.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if Banner.delete(id):
            return success_response(message="Banner deleted successfully")
        return error_response("Banner not found", 404)
    except Error as e:
        return error_response(f"Error deleting banner: {e}", 500)