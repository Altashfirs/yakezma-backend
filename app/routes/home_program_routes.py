from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.home_program_model import HomeProgram
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_home_program = Blueprint('home_program', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_home_program.route('/', methods=['GET'])
def get_all():
    try:
        data = HomeProgram.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_home_program.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = HomeProgram.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Program not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_home_program.route('/', methods=['POST'])
def create():
    try:
        if 'image' not in request.files or 'title' not in request.form:
            return error_response("Missing image file or title", 400)
        
        file = request.files['image']
        title = request.form['title']
        
        if file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(file.filename):
            return error_response("Invalid file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        filename = secure_filename(title) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)
        
        data = {
            'title': title,
            'description': request.form.get('description'),
            'image_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}",
            'link': request.form.get('link'),
            'is_active': request.form.get('is_active', 1)
        }
        
        id = HomeProgram.create(data)
        return success_response({"id": id}, "Program created successfully")
    except Error as e:
        return error_response(f"Error creating program: {e}", 500)

@bp_home_program.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = {}
        if 'image' in request.files:
            file = request.files['image']
            if file.filename and allowed_file(file.filename):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('title', '')) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                file.save(file_path)
                data['image_url'] = f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}"
        
        data['title'] = request.form.get('title')
        if not data['title']:
            return error_response("Missing title", 400)
        
        data['description'] = request.form.get('description')
        data['link'] = request.form.get('link')
        data['is_active'] = request.form.get('is_active', 1)
        
        if HomeProgram.update(id, data):
            return success_response(message="Program updated successfully")
        return error_response("Program not found", 404)
    except Error as e:
        return error_response(f"Error updating program: {e}", 500)

@bp_home_program.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if HomeProgram.delete(id):
            return success_response(message="Program deleted successfully")
        return error_response("Program not found", 404)
    except Error as e:
        return error_response(f"Error deleting program: {e}", 500)