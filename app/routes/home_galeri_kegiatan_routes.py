from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.home_galeri_kegiatan_model import HomeGaleriKegiatan
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_home_galeri_kegiatan = Blueprint('home_galeri_kegiatan', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_home_galeri_kegiatan.route('/', methods=['GET'])
def get_all():
    # ... (tidak ada perubahan) ...
    try:
        data = HomeGaleriKegiatan.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_home_galeri_kegiatan.route('/<id>', methods=['GET'])
def get_by_id(id):
    # ... (tidak ada perubahan) ...
    try:
        data = HomeGaleriKegiatan.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Galeri kegiatan not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_home_galeri_kegiatan.route('/', methods=['POST'])
def create():
    try:
        # [UBAH] Sesuaikan validasi dengan key dan nama kolom SQL
        if 'foto' not in request.files or 'judul_kegiatan' not in request.form:
            return error_response("Missing 'foto' file or 'judul_kegiatan'", 400)
        
        file = request.files['foto']
        # [UBAH] Gunakan key yang benar dari form
        judul_kegiatan = request.form['judul_kegiatan']
        
        if file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(file.filename):
            return error_response("Invalid file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        filename = secure_filename(judul_kegiatan) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)
        
        # [UBAH] Buat dictionary 'data' agar sesuai dengan kolom SQL
        data = {
            'judul_kegiatan': judul_kegiatan,
            'kategori_kegiatan': request.form.get('kategori_kegiatan'),
            'lokasi_kegiatan': request.form.get('lokasi_kegiatan'),
            'tanggal_kegiatan': request.form.get('tanggal_kegiatan'),
            'deskripsi_kegiatan': request.form.get('deskripsi_kegiatan'),
            'foto_link': f"https://api-yakezma.bizpro.my.id/uploads/{filename}", # Asumsi path ini benar
            'status': request.form.get('status', 'Selesai') # Menggunakan 'status'
        }
        
        id = HomeGaleriKegiatan.create(data)
        return success_response({"id": id}, "Galeri kegiatan created successfully")
    except Error as e:
        return error_response(f"Error creating galeri kegiatan: {e}", 500)

@bp_home_galeri_kegiatan.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = {}
        
        # [UBAH] Gunakan key yang benar dari form
        if 'judul_kegiatan' in request.form:
            data['judul_kegiatan'] = request.form.get('judul_kegiatan')
        if not data.get('judul_kegiatan') and not HomeGaleriKegiatan.get_by_id(id):
             return error_response("Missing 'judul_kegiatan'", 400)

        # Logika upload file (jika ada file baru)
        if 'foto' in request.files:
            file = request.files['foto']
            if file.filename and allowed_file(file.filename):
                random_id = str(uuid.uuid4())[:8]
                # Gunakan judul baru jika ada, jika tidak, gunakan judul lama dari DB
                title_for_filename = data.get('judul_kegiatan', HomeGaleriKegiatan.get_by_id(id)['judul_kegiatan'])
                filename = secure_filename(title_for_filename) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                file.save(file_path)
                data['foto_link'] = f"https://api-yakezma.bizpro.my.id/uploads/{filename}"
        
        # [UBAH] Ambil semua field lain dari form
        if 'kategori_kegiatan' in request.form:
            data['kategori_kegiatan'] = request.form.get('kategori_kegiatan')
        if 'lokasi_kegiatan' in request.form:
            data['lokasi_kegiatan'] = request.form.get('lokasi_kegiatan')
        if 'tanggal_kegiatan' in request.form:
            data['tanggal_kegiatan'] = request.form.get('tanggal_kegiatan')
        if 'deskripsi_kegiatan' in request.form:
            data['deskripsi_kegiatan'] = request.form.get('deskripsi_kegiatan')
        if 'status' in request.form:
            data['status'] = request.form.get('status')
        
        if HomeGaleriKegiatan.update(id, data):
            return success_response(message="Galeri kegiatan updated successfully")
        return error_response("Galeri kegiatan not found", 404)
    except Error as e:
        return error_response(f"Error updating galeri kegiatan: {e}", 500)

@bp_home_galeri_kegiatan.route('/<id>', methods=['DELETE'])
def delete(id):
    # ... (tidak ada perubahan) ...
    try:
        if HomeGaleriKegiatan.delete(id):
            return success_response(message="Galeri kegiatan deleted successfully")
        return error_response("Galeri kegiatan not found", 404)
    except Error as e:
        return error_response(f"Error deleting galeri kegiatan: {e}", 500)