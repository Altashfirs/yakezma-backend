from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.tentang_kami_donation_accounts_model import TentangKamiDonationAccounts
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_tentang_kami_donation_accounts = Blueprint('Tentang_kami_donation_accounts', __name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_tentang_kami_donation_accounts.route('/', methods=['GET'])
def get_all():
    try:
        data = TentangKamiDonationAccounts.get_all()
        return success_response(data)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_tentang_kami_donation_accounts.route('/<id>', methods=['GET'])
def get_by_id(id):
    try:
        data = TentangKamiDonationAccounts.get_by_id(id)
        if data:
            return success_response(data)
        return error_response("Donation account not found", 404)
    except Error as e:
        return error_response(f"Error fetching data: {e}", 500)

@bp_tentang_kami_donation_accounts.route('/', methods=['POST'])
def create():
    try:
        if 'bank_logo' not in request.files or 'bank_name' not in request.form or 'account_number' not in request.form:
            return error_response("Missing bank_logo file, bank_name, or account_number", 400)
        
        file = request.files['bank_logo']
        bank_name = request.form['bank_name']
        
        if file.filename == '':
            return error_response("No selected file", 400)
        if not allowed_file(file.filename):
            return error_response("Invalid file extension", 400)

        random_id = str(uuid.uuid4())[:8]
        filename = secure_filename(bank_name) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)
        
        data = {
            'bank_name': bank_name,
            'account_number': request.form['account_number'],
            'bank_logo_url': f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}",
            'is_active': request.form.get('is_active', 1)
        }
        
        id = TentangKamiDonationAccounts.create(data)
        return success_response({"id": id}, "Donation account created successfully")
    except Error as e:
        return error_response(f"Error creating donation account: {e}", 500)

@bp_tentang_kami_donation_accounts.route('/<id>', methods=['PUT'])
def update(id):
    try:
        data = {}
        if 'bank_logo' in request.files:
            file = request.files['bank_logo']
            if file.filename and allowed_file(file.filename):
                random_id = str(uuid.uuid4())[:8]
                filename = secure_filename(request.form.get('bank_name', '')) + '-' + random_id + '.' + file.filename.rsplit('.', 1)[1].lower()
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                file.save(file_path)
                data['bank_logo_url'] = f"https://api-yakezma.bizpro.my.id/public/uploads/{filename}"
        
        data['bank_name'] = request.form.get('bank_name')
        data['account_number'] = request.form.get('account_number')
        if not data['bank_name'] or not data['account_number']:
            return error_response("Missing bank_name or account_number", 400)
        
        data['is_active'] = request.form.get('is_active', 1)
        
        if TentangKamiDonationAccounts.update(id, data):
            return success_response(message="Donation account updated successfully")
        return error_response("Donation account not found", 404)
    except Error as e:
        return error_response(f"Error updating donation account: {e}", 500)

@bp_tentang_kami_donation_accounts.route('/<id>', methods=['DELETE'])
def delete(id):
    try:
        if TentangKamiDonationAccounts.delete(id):
            return success_response(message="Donation account deleted successfully")
        return error_response("Donation account not found", 404)
    except Error as e:
        return error_response(f"Error deleting donation account: {e}", 500)