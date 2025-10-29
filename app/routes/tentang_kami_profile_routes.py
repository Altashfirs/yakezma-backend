from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models import tentang_kami_profile_model as model

bp_tentang_kami_profile = Blueprint('tentang_kami_profile', __name__)

# ✅ GET ALL
@bp_tentang_kami_profile.route('/', methods=['GET'])
def get_all():
    try:
        data = model.get_all_tentang_kami_profile()
        return success_response(data)
    except Exception as e:
        return error_response(f"Failed to fetch data: {str(e)}", 500)

# ✅ GET BY ID
@bp_tentang_kami_profile.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    try:
        data = model.get_tentang_kami_profile_by_id(id)
        if data:
            return success_response(data)
        return error_response("Data not found", 404)
    except Exception as e:
        return error_response(f"Failed to fetch data: {str(e)}", 500)

# ✅ CREATE
@bp_tentang_kami_profile.route('/', methods=['POST'])
def create():
    try:
        payload = request.json
        new_id = model.create_tentang_kami_profile(payload)
        return success_response({"id": new_id}, "Tentang_kami_Profile created successfully"), 201
    except Exception as e:
        return error_response(f"Failed to create data: {str(e)}", 500)

# ✅ UPDATE
@bp_tentang_kami_profile.route('/<int:id>', methods=['PUT'])
def update(id):
    try:
        payload = request.json
        affected = model.update_tentang_kami_profile(id, payload)
        if affected:
            return success_response(None, "Tentang_kami_Profile updated successfully")
        return error_response("Data not found", 404)
    except Exception as e:
        return error_response(f"Failed to update data: {str(e)}", 500)

# ✅ DELETE
@bp_tentang_kami_profile.route('/<int:id>', methods=['DELETE'])
def delete(id):
    try:
        affected = model.delete_tentang_kami_profile(id)
        if affected:
            return success_response(None, "Tentang_kami_Profile deleted successfully")
        return error_response("Data not found", 404)
    except Exception as e:
        return error_response(f"Failed to delete data: {str(e)}", 500)
