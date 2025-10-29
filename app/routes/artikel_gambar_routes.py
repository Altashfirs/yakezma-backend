from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.artikel_gambar_model import ArtikelGambar
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_artikel_gambar = Blueprint('artikel_gambar', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_artikel_gambar.route('/', methods=['GET'])
def get_all():
    try:
        data = ArtikelGambar.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_gambar.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = ArtikelGambar.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Artikel gambar not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_gambar.route('/', methods=['POST'])
def create():
    try:
        if 'gambar' not in request.files or 'judul' not in request.form:
            return error_response("Missing gambar file or judul", 400)
        
        file = request.files['gambar']
        judul = request.form['judul']
        
        if file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(file.filename):
            return error_response("Invalid file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        filename = secure_filename(judul) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)
        
        data = {
            'gambar': f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}",
            'judul': judul,
            'deskripsi': request.form.get('deskripsi'),
            'tanggal_penerbitan': request.form.get('tanggal_penerbitan'),
            'link': request.form.get('link')
        }
        
        id = ArtikelGambar.create(data)
        return success_response({"id": id}, "Artikel gambar created successfully")
    except Error as e:
        return error_response(f"Error creating artikel gambar: {e}", 500)

@bp_artikel_gambar.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = {}
        if 'gambar' in request.files:
            file = request.files['gambar']
            if file.filename and allowed_file(file.filename):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('judul', '')) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                file.save(file_path)
                data['gambar'] = f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}"
        
        data['judul'] = request.form.get('judul')
        if not data['judul']:
            return error_response("Missing judul", 400)
        
        data['deskripsi'] = request.form.get('deskripsi')
        data['tanggal_penerbitan'] = request.form.get('tanggal_penerbitan')
        data['link'] = request.form.get('link')
        
        if ArtikelGambar.update(id, data):
            return success_response(message="Artikel gambar updated successfully")
        return error_response("Artikel gambar not found", 404)
    except Error as e:
        return error_response(f"Error updating artikel gambar: {e}", 500)

@bp_artikel_gambar.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if ArtikelGambar.delete(id):
            return success_response(message="Artikel gambar deleted successfully")
        return error_response("Artikel gambar not found", 404)
    except Error as e:
        return error_response(f"Error deleting artikel gambar: {e}", 500)