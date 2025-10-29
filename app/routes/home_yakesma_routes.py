from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.home_yakesma_model import HomeYakesma
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_home_yakesma = Blueprint('home_yakesma', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_home_yakesma.route('/', methods=['GET'])
def get_all():
    try:
        data = HomeYakesma.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_home_yakesma.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = HomeYakesma.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Data not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_home_yakesma.route('/', methods=['POST'])
def create():
    try:
        if 'title' not in request.form:
            return error_response("Missing title", 400)

        file = request.files.get('main_image')
        image_url = None
        if file and allowed_file(file.filename):
            random_id = str(uuid.uuid4())[:8]
            filename = secure_filename(request.form['title']) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
            file_path = os.path.join(UPLOAD_FOLDER, filename)
            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            file.save(file_path)
            image_url = f"https://api-yakezma.bizpro.my.id/uploads/{filename}"

        data = {
            'title': request.form.get('title'),
            'subtitle': request.form.get('subtitle'),
            'description': request.form.get('description'),
            'main_image_url': image_url,
            'main_image_alt': request.form.get('main_image_alt'),
            'additional_images': request.form.get('additional_images'),
            'cta_text': request.form.get('cta_text'),
            'cta_url': request.form.get('cta_url'),
            'background_color': request.form.get('background_color'),
            'order_index': request.form.get('order_index', 0),
            'is_active': request.form.get('is_active', 1),
            'start_date': request.form.get('start_date'),
            'end_date': request.form.get('end_date')
        }

        new_id = HomeYakesma.create(data)
        return success_response({'id': new_id}, "Data created successfully")

    except Error as e:
        return error_response(f"Error creating data: {e}", 500)

@bp_home_yakesma.route('/<id>', methods=['PUT'])
def update(id):
    try:
        file = request.files.get('main_image')
        image_url = request.form.get('main_image_url')
        if file and allowed_file(file.filename):
            random_id = str(uuid.uuid4())[:8]
            filename = secure_filename(request.form.get('title', '')) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
            file_path = os.path.join(UPLOAD_FOLDER, filename)
            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            file.save(file_path)
            image_url = f"https://api-yakezma.bizpro.my.id/uploads/{filename}"

        data = {
            'title': request.form.get('title'),
            'subtitle': request.form.get('subtitle'),
            'description': request.form.get('description'),
            'main_image_url': image_url,
            'main_image_alt': request.form.get('main_image_alt'),
            'additional_images': request.form.get('additional_images'),
            'cta_text': request.form.get('cta_text'),
            'cta_url': request.form.get('cta_url'),
            'background_color': request.form.get('background_color'),
            'order_index': request.form.get('order_index', 0),
            'is_active': request.form.get('is_active', 1),
            'start_date': request.form.get('start_date'),
            'end_date': request.form.get('end_date')
        }

        if HomeYakesma.update(id, data):
            return success_response(message="Data updated successfully")
        return error_response("Data not found", 404)
    except Error as e:
        return error_response(f"Error updating data: {e}", 500)

@bp_home_yakesma.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if HomeYakesma.delete(id):
            return success_response(message="Data deleted successfully")
        return error_response("Data not found", 404)
    except Error as e:
        return error_response(f"Error deleting data: {e}", 500)
