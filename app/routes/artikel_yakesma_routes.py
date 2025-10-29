from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.artikel_yakesma_model import ArtikelYakesma
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_artikel_yakesma = Blueprint('Artikel_yakesma', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_artikel_yakesma.route('/', methods=['GET'])
def get_all():
    try:
        data = ArtikelYakesma.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_yakesma.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = ArtikelYakesma.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Artikel yakesma not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_artikel_yakesma.route('/', methods=['POST'])
def create():
    try:
        if 'gambar' not in request.files or 'judul_artikel' not in request.form or 'tanggal' not in request.form or 'penulis' not in request.form or 'status' not in request.form:
            return error_response("Missing required fields or gambar file", 400)
        
        file = request.files['gambar']
        judul_artikel = request.form['judul_artikel']
        
        if file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(file.filename):
            return error_response("Invalid file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        filename = secure_filename(judul_artikel) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)
        
        data = {
            'gambar': f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}",
            'judul_artikel': judul_artikel,
            'tanggal': request.form['tanggal'],
            'penulis': request.form['penulis'],
            'deskripsi': request.form.get('deskripsi'),
            'konten': request.form.get('konten'),
            'link_baca': request.form.get('link_baca'),
            'deskripsi2': request.form.get('deskripsi2'),
            'deskripsi3': request.form.get('deskripsi3'),
            'deskripsi4': request.form.get('deskripsi4'),
            'deskripsi5': request.form.get('deskripsi5'),
            'deskripsi6': request.form.get('deskripsi6'),
            'deskripsi7': request.form.get('deskripsi7'),
            'status': request.form['status']
        }
        
        id = ArtikelYakesma.create(data)
        return success_response({"id": id}, "Artikel yakesma created successfully")
    except Error as e:
        return error_response(f"Error creating artikel yakesma: {e}", 500)

@bp_artikel_yakesma.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = {}
        if 'gambar' in request.files:
            file = request.files['gambar']
            if file.filename and allowed_file(file.filename):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('judul_artikel', '')) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                file.save(file_path)
                data['gambar'] = f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}"
        
        data['judul_artikel'] = request.form.get('judul_artikel')
        data['tanggal'] = request.form.get('tanggal')
        data['penulis'] = request.form.get('penulis')
        data['status'] = request.form.get('status')
        if not all([data['judul_artikel'], data['tanggal'], data['penulis'], data['status']]):
            return error_response("Missing required fields", 400)
        
        data['deskripsi'] = request.form.get('deskripsi')
        data['konten'] = request.form.get('konten')
        data['link_baca'] = request.form.get('link_baca')
        data['deskripsi2'] = request.form.get('deskripsi2')
        data['deskripsi3'] = request.form.get('deskripsi3')
        data['deskripsi4'] = request.form.get('deskripsi4')
        data['deskripsi5'] = request.form.get('deskripsi5')
        data['deskripsi6'] = request.form.get('deskripsi6')
        data['deskripsi7'] = request.form.get('deskripsi7')
        
        if ArtikelYakesma.update(id, data):
            return success_response(message="Artikel yakesma updated successfully")
        return error_response("Artikel yakesma not found", 404)
    except Error as e:
        return error_response(f"Error updating artikel yakesma: {e}", 500)

@bp_artikel_yakesma.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if ArtikelYakesma.delete(id):
            return success_response(message="Artikel yakesma deleted successfully")
        return error_response("Artikel yakesma not found", 404)
    except Error as e:
        return error_response(f"Error deleting artikel yakesma: {e}", 500)