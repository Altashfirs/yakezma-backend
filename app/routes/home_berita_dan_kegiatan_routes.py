from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.home_berita_dan_kegiatan_model import HomeBeritaDanKegiatan
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_home_berita_dan_kegiatan = Blueprint('home_berita_dan_kegiatan', __name__)
# Ensure UPLOAD_FOLDER exists or adjust path as needed
UPLOAD_FOLDER = 'uploads'
# Make sure this path is served statically by your Flask app or web server
# Example: app.static_folder = 'uploads', app.static_url_path = '/uploads'
BASE_URL = 'https://api-yakezma.bizpro.my.id' # Or your actual base URL

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_home_berita_dan_kegiatan.route('/', methods=['GET'])
def get_all():
    try:
        data = HomeBeritaDanKegiatan.get_all()
        return success_response(data) # Assumes success_response handles status code 200 by default
    except Error as e:
        return error_response(f"Database error fetching data: {e}", 500)
    except Exception as e:
        return error_response(f"An unexpected error occurred: {e}", 500)


@bp_home_berita_dan_kegiatan.route('/<id>', methods=['GET'])
def get_by_id(id):
    # Basic validation for ID format might be useful
    try:
        data = HomeBeritaDanKegiatan.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Berita dan kegiatan not found", 404)
    except Error as e:
        return error_response(f"Database error fetching data: {e}", 500)
    except Exception as e:
        return error_response(f"An unexpected error occurred: {e}", 500)

@bp_home_berita_dan_kegiatan.route('/', methods=['POST'])
def create():
    try:
        # Expect 'gambar' file and 'judul' form field (matching SQL)
        if 'gambar' not in request.files or 'judul' not in request.form:
            return error_response("Missing 'gambar' file or 'judul' field", 400)

        file = request.files['gambar']
        # Use correct key 'judul'
        judul = request.form['judul']

        if not judul:
             return error_response("'judul' cannot be empty", 400)
        if file.filename == '':
            return error_response("No file selected for 'gambar'", 400)
        if not allowed_file(file.filename):
            return error_response(f"Invalid file extension for 'gambar'. Allowed: {', '.join(ALLOWED_EXTENSIONS)}", 400)

        # Generate unique filename based on UUID and original extension
        file_ext = file.filename.rsplit('.', 1)[1].lower()
        unique_filename = f"{uuid.uuid4()}.{file_ext}"

        file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

        # Ensure upload folder exists
        try:
            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        except OSError as e:
             return error_response(f"Could not create upload directory: {e}", 500)

        file.save(file_path)

        # Construct the URL accessible by the frontend
        # IMPORTANT: Ensure '/uploads/' path is correctly served by your server
        gambar_url = f"{BASE_URL}/uploads/{unique_filename}"

        # Create data dictionary matching SQL columns
        data = {
            'judul': judul,
            'tanggal': request.form.get('tanggal'),
            'lokasi': request.form.get('lokasi'),
            'deskripsi_singkat': request.form.get('deskripsi_singkat'),
            'gambar_url': gambar_url, # Use the generated URL
            'link_berita': request.form.get('link_berita'),
            'kategori': request.form.get('kategori')
            # 'is_active' is removed as it's not in the SQL schema
        }

        # Validate required date format if necessary before passing to model
        if not data.get('tanggal'):
            return error_response("Missing 'tanggal' field", 400)
        # Add more specific validation as needed (e.g., date format YYYY-MM-DD)


        new_id = HomeBeritaDanKegiatan.create(data)

        # [FIX] Correct call to success_response: include message in data, pass status code as second argument
        response_data = {
            "id": new_id,
            "message": "Berita dan kegiatan created successfully"
        }
        return success_response(response_data, 201)

    except Error as e:
         # Log the database error for debugging
        print(f"Database error during creation: {e}")
        return error_response(f"Database error creating berita dan kegiatan", 500)
    except Exception as e:
         # Log unexpected errors
        print(f"Unexpected error during creation: {e}")
        return error_response(f"An unexpected error occurred: {e}", 500)


@bp_home_berita_dan_kegiatan.route('/<id>', methods=['PUT'])
def update(id):
    # Basic validation for ID format
    try:
        data = {}
        # Check if item exists first
        existing_item = HomeBeritaDanKegiatan.get_by_id(id)
        if not existing_item:
            return error_response("Berita dan kegiatan not found", 404)

        # Handle file upload if a new 'gambar' is provided
        if 'gambar' in request.files:
            file = request.files['gambar']
            if file and file.filename and allowed_file(file.filename):
                # Optional: Delete old file before saving new one
                # old_file_path = existing_item['gambar_url'].replace(f"{BASE_URL}/uploads/", f"{UPLOAD_FOLDER}/")
                # if os.path.exists(old_file_path):
                #     try:
                #         os.remove(old_file_path)
                #     except OSError as e:
                #         print(f"Error removing old file {old_file_path}: {e}") # Log error but continue

                file_ext = file.filename.rsplit('.', 1)[1].lower()
                unique_filename = f"{uuid.uuid4()}.{file_ext}"
                file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

                try:
                    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                    file.save(file_path)
                    data['gambar_url'] = f"{BASE_URL}/uploads/{unique_filename}"
                except OSError as e:
                    return error_response(f"Could not save uploaded file: {e}", 500)
            elif file and file.filename and not allowed_file(file.filename):
                 return error_response(f"Invalid file extension for 'gambar'. Allowed: {', '.join(ALLOWED_EXTENSIONS)}", 400)

        # Get data using SQL column names from request.form
        # Only add to 'data' if the field exists in the form to allow partial updates
        if 'judul' in request.form:
             title = request.form.get('judul')
             if not title: # Check if title is empty if provided
                 return error_response("'judul' cannot be empty", 400)
             data['judul'] = title
        if 'tanggal' in request.form:
             data['tanggal'] = request.form.get('tanggal')
             if not data['tanggal']: return error_response("Missing 'tanggal' field", 400) # Assuming date is required on update too
        if 'lokasi' in request.form:
             data['lokasi'] = request.form.get('lokasi')
        if 'deskripsi_singkat' in request.form:
             data['deskripsi_singkat'] = request.form.get('deskripsi_singkat')
        if 'link_berita' in request.form:
             data['link_berita'] = request.form.get('link_berita')
        if 'kategori' in request.form:
             data['kategori'] = request.form.get('kategori')
        # 'is_active' is removed

        if not data and 'gambar_url' not in data:
            return error_response("No data provided for update", 400)

        if HomeBeritaDanKegiatan.update(id, data):
            # Fetch the updated item to return it
            updated_item = HomeBeritaDanKegiatan.get_by_id(id)
            # Use default status code (200 for PUT success) or specify if needed
            return success_response(updated_item, message="Berita dan kegiatan updated successfully")
        else:
             # This might happen if the ID was valid but update failed in DB for other reasons
             # Model returns False if rowcount is 0, which could mean ID not found or data identical
             # Since we check existence above, assume DB error if update returns False
             return error_response("Failed to update berita dan kegiatan in database", 500)

    except Error as e:
        print(f"Database error during update for ID {id}: {e}")
        return error_response(f"Database error updating berita dan kegiatan", 500)
    except Exception as e:
        print(f"Unexpected error during update for ID {id}: {e}")
        return error_response(f"An unexpected error occurred: {e}", 500)


@bp_home_berita_dan_kegiatan.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
         # Optional: Delete associated image file first
         item_to_delete = HomeBeritaDanKegiatan.get_by_id(id)
         if item_to_delete and item_to_delete.get('gambar_url'):
             # Construct path relative to the Flask app's root or UPLOAD_FOLDER base
             filename_to_delete = item_to_delete['gambar_url'].split('/')[-1] # Get filename from URL
             file_to_delete = os.path.join(UPLOAD_FOLDER, filename_to_delete)

             if os.path.exists(file_to_delete):
                 try:
                     os.remove(file_to_delete)
                     print(f"Deleted file: {file_to_delete}")
                 except OSError as e:
                     print(f"Error deleting file {file_to_delete}: {e}") # Log error, but proceed with DB delete

         # Now delete from database
         if HomeBeritaDanKegiatan.delete(id):
             # Use default status code (200 for DELETE success)
             return success_response(message="Berita dan kegiatan deleted successfully")
         else: # Model returns False if rowcount is 0 (ID not found)
             return error_response("Berita dan kegiatan not found", 404)

    except Error as e:
        print(f"Database error during delete for ID {id}: {e}")
        return error_response(f"Database error deleting berita dan kegiatan", 500)
    except Exception as e:
        print(f"Unexpected error during delete for ID {id}: {e}")
        return error_response(f"An unexpected error occurred: {e}", 500)