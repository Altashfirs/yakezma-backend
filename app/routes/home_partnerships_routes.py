from flask import Blueprint, request
from app.utils.response import success_response, error_response
from app.models.home_partnerships_model import HomePartnerships
from mysql.connector import Error
from werkzeug.utils import secure_filename
import uuid
import os

bp_home_partnerships = Blueprint('home_partnerships', __name__)
UPLOAD_FOLDER = 'uploads' # Ensure this folder exists and is writable
BASE_URL = 'https://api-yakezma.bizpro.my.id' # Your API base URL
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    # Added check for None or empty filename
    return filename and '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp_home_partnerships.route('/', methods=['GET'])
def get_all():
    try:
        data = HomePartnerships.get_all()
        # Handle case where model might return None due to connection issue caught in model
        if data is None:
             # Log this specific scenario
             print("Error: get_all received None from model, likely DB connection issue.")
             return error_response("Failed to retrieve partnerships (DB connection error)", 500)
        return success_response(data)
    except Error as e:
        # Log the specific MySQL error
        print(f"Database error in get_all partnerships: {e}")
        return error_response(f"Database error fetching partnerships", 500)
    except Exception as e:
        # Log any other unexpected errors
        print(f"Unexpected error in get_all partnerships: {e}")
        return error_response(f"An unexpected error occurred: {e}", 500)


@bp_home_partnerships.route('/<id>', methods=['GET'])
def get_by_id(id):
     # Basic ID format validation
    try:
        data = HomePartnerships.get_by_id(id)
        if data:
            return success_response(data)
        else:
             # Model correctly returns None if not found
             return error_response("Partnership not found", 404)
    except Error as e:
        print(f"Database error in get_by_id partnership (ID: {id}): {e}")
        return error_response(f"Database error fetching partnership", 500)
    except Exception as e:
        print(f"Unexpected error in get_by_id partnership (ID: {id}): {e}")
        return error_response(f"An unexpected error occurred: {e}", 500)

@bp_home_partnerships.route('/', methods=['POST'])
def create():
    try:
        # [UBAH] Expect 'logo' file and 'nama_mitra' form field
        if 'logo' not in request.files:
            return error_response("Missing 'logo' file part", 400)
        if 'nama_mitra' not in request.form:
             return error_response("Missing 'nama_mitra' field", 400)

        file = request.files['logo']
        # [UBAH] Get 'nama_mitra' from form
        nama_mitra = request.form['nama_mitra']

        if not nama_mitra:
             return error_response("'nama_mitra' cannot be empty", 400)
        if not file or not file.filename:
            return error_response("No file selected for 'logo'", 400)
        if not allowed_file(file.filename):
            return error_response(f"Invalid file extension for 'logo'. Allowed: {', '.join(ALLOWED_EXTENSIONS)}", 400)

        # Generate a unique filename using UUID
        file_ext = file.filename.rsplit('.', 1)[1].lower()
        unique_filename = f"{uuid.uuid4()}.{file_ext}" # Use full UUID for filename uniqueness
        file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

        try:
            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            file.save(file_path)
        except Exception as e:
            print(f"Error saving logo file {file_path}: {e}")
            return error_response("Could not save uploaded logo file", 500)

        # Construct the accessible URL for the logo
        # Ensure '/public/uploads/' or just '/uploads/' matches how you serve static files
        logo_url = f"{BASE_URL}/uploads/{unique_filename}" # Adjusted path

        # [UBAH] Create data dictionary matching the corrected model
        data_to_create = {
            'nama_mitra': nama_mitra,
            'logo_url': logo_url
            # 'link' and 'is_active' are removed
        }

        # Call the model to create the record
        new_id = HomePartnerships.create(data_to_create)
        if not new_id:
             # Should not happen if create raises exceptions, but handle defensively
             print("Error: Model create method returned no ID.")
             return error_response("Failed to create partnership record", 500)

        # Return success with the new ID
        response_data = {
            "id": new_id,
            "message": "Partnership created successfully"
        }
        return success_response(response_data, 201) # Use 201 Created status

    except Error as e:
        print(f"Database error during partnership creation: {e}")
        return error_response(f"Database error creating partnership", 500)
    except Exception as e:
        print(f"Unexpected error during partnership creation: {e}")
        # Specifically check for NoneType connection errors possibly raised from model
        if isinstance(e, AttributeError) and "'NoneType' object has no attribute 'cursor'" in str(e):
             return error_response("Database connection failed during creation", 500)
        return error_response(f"An unexpected error occurred: {e}", 500)


@bp_home_partnerships.route('/<id>', methods=['PUT'])
def update(id):
     # Basic ID format validation
    try:
         # Check if item exists first
        existing_item = None
        try:
            existing_item = HomePartnerships.get_by_id(id)
            if existing_item is None:
                 return error_response("Partnership not found", 404)
        except Error as e:
             print(f"DB error checking existence for update (ID: {id}): {e}")
             return error_response("Database error checking partnership", 500)
        except AttributeError as ae: # Catch NoneType from get_db_connection inside get_by_id
             if "'NoneType' object has no attribute 'cursor'" in str(ae):
                  print(f"DB Connection error checking existence for update (ID: {id}): {ae}")
                  return error_response("Database connection failed checking partnership", 500)
             raise ae # Re-raise other AttributeErrors
        except Exception as e:
             print(f"Unexpected error checking existence for update (ID: {id}): {e}")
             return error_response("Unexpected error checking partnership", 500)


        data_to_update = {}
        new_logo_uploaded = False

        # Handle optional logo update
        if 'logo' in request.files:
            file = request.files['logo']
            if file and file.filename: # Check if a file was actually uploaded
                if allowed_file(file.filename):
                    # Delete old logo file if it exists
                    if existing_item.get('logo_url'):
                        try:
                            old_filename = existing_item['logo_url'].split('/')[-1]
                            old_filepath = os.path.join(UPLOAD_FOLDER, old_filename)
                            if os.path.exists(old_filepath):
                                os.remove(old_filepath)
                                print(f"Deleted old logo: {old_filepath}")
                        except Exception as e:
                            print(f"Error deleting old logo file {old_filepath}: {e}") # Log and continue

                    # Save new logo file
                    file_ext = file.filename.rsplit('.', 1)[1].lower()
                    unique_filename = f"{uuid.uuid4()}.{file_ext}"
                    file_path = os.path.join(UPLOAD_FOLDER, unique_filename)
                    try:
                        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
                        file.save(file_path)
                        data_to_update['logo_url'] = f"{BASE_URL}/uploads/{unique_filename}" # Adjusted path
                        new_logo_uploaded = True
                    except Exception as e:
                        print(f"Error saving updated logo file {file_path}: {e}")
                        return error_response("Could not save updated logo", 500)
                else:
                    return error_response(f"Invalid file extension for 'logo'. Allowed: {', '.join(ALLOWED_EXTENSIONS)}", 400)


        # [UBAH] Get 'nama_mitra' if provided in the form
        if 'nama_mitra' in request.form:
             nama_mitra = request.form['nama_mitra']
             if not nama_mitra:
                  return error_response("'nama_mitra' cannot be empty", 400)
             data_to_update['nama_mitra'] = nama_mitra

        # [UBAH] Remove 'link' and 'is_active'
        # if 'link' in request.form:
        #     data_to_update['link'] = request.form.get('link')
        # if 'is_active' in request.form:
        #     data_to_update['is_active'] = request.form.get('is_active', 1)

        # Check if anything needs updating
        if not data_to_update:
             return success_response(existing_item, message="No changes detected")

        # Call model update
        update_successful = HomePartnerships.update(id, data_to_update)

        if update_successful:
             # Fetch and return the updated item
             try:
                 updated_item = HomePartnerships.get_by_id(id)
                 if updated_item is None:
                     # Should not happen if update was successful and ID valid
                     print(f"Error: Could not fetch updated partnership (ID: {id}) after successful update.")
                     return error_response("Update successful, but failed to fetch updated data", 500)
                 return success_response(updated_item, message="Partnership updated successfully")
             except Error as e:
                 print(f"DB error fetching updated partnership (ID: {id}): {e}")
                 # Update likely worked, return success without data
                 return success_response({"id": id}, message="Update successful, but error fetching updated data")
             except AttributeError as ae: # Catch NoneType from get_db_connection
                  if "'NoneType' object has no attribute 'cursor'" in str(ae):
                       print(f"DB Connection error fetching updated partnership (ID: {id}): {ae}")
                       return success_response({"id": id}, message="Update successful, but DB connection error fetching updated data")
                  raise ae
             except Exception as e:
                  print(f"Unexpected error fetching updated partnership (ID: {id}): {e}")
                  return error_response("Update successful, but unexpected error fetching updated data", 500)
        else:
             # Model update returned False (rowcount was 0) - Already checked existence, so likely DB error
             print(f"Error: Model update returned False for ID {id}")
             return error_response("Failed to update partnership (DB error or no rows affected)", 500)

    except Error as e:
        print(f"Database error during partnership update (ID: {id}): {e}")
        return error_response(f"Database error updating partnership", 500)
    except AttributeError as ae: # Catch NoneType from get_db_connection calls within this route/model
        if "'NoneType' object has no attribute 'cursor'" in str(ae):
            print(f"DB Connection error during partnership update (ID: {id}): {ae}")
            return error_response("Database connection failed during update", 500)
        print(f"Unexpected AttributeError during update (ID: {id}): {ae}")
        return error_response(f"An unexpected error occurred during update: {ae}", 500)
    except Exception as e:
        print(f"Unexpected error during partnership update (ID: {id}): {e}")
        return error_response(f"An unexpected error occurred: {e}", 500)


@bp_home_partnerships.route('/<id>', methods=['DELETE'])
def delete(id):
     # Basic ID format validation
    if not id or len(id) != 36:
        return error_response("Invalid ID format", 400)
    try:
        # Get item details first to find the logo file
        item_to_delete = None
        try:
             item_to_delete = HomePartnerships.get_by_id(id)
        except Error as e:
             print(f"DB error checking item before delete (ID: {id}): {e}")
             # Proceed to delete attempt, maybe DB recovers
        except AttributeError as ae: # Catch NoneType
             if "'NoneType' object has no attribute 'cursor'" in str(ae):
                  print(f"DB Connection error checking before delete (ID: {id}): {ae}")
                  return error_response("Database connection failed before delete", 500)
             raise ae # Other AttributeErrors
        except Exception as e:
             print(f"Unexpected error checking before delete (ID: {id}): {e}")
             # Proceed cautiously

        if item_to_delete is None:
              # If check succeeded and it's None, it's not found
              # If check failed with error, delete might still work or fail, let it try
              if 'e' not in locals() or isinstance(e, Error) or isinstance(e, AttributeError) : # Avoid masking the "not found" if check failed due to error
                   pass # Allow delete attempt below
              else:
                  return error_response("Partnership not found", 404)


        # Attempt to delete the logo file
        if item_to_delete and item_to_delete.get('logo_url'):
            try:
                filename = item_to_delete['logo_url'].split('/')[-1]
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                if os.path.exists(filepath):
                    os.remove(filepath)
                    print(f"Deleted logo file: {filepath}")
            except Exception as e:
                print(f"Error deleting logo file {filepath}: {e}") # Log error, but continue DB delete

        # Attempt to delete the database record
        delete_successful = HomePartnerships.delete(id)

        if delete_successful:
            return success_response(message="Partnership deleted successfully")
        else:
             # If item_to_delete was confirmed None earlier, return 404
             if item_to_delete is None and ('e' not in locals() or not isinstance(e, Error) and not isinstance(e, AttributeError)):
                  return error_response("Partnership not found", 404)
             # Otherwise, delete failed likely due to DB error
             print(f"Error: Model delete returned False for ID {id}")
             return error_response("Failed to delete partnership (DB error or not found)", 500)

    except Error as e:
        print(f"Database error during partnership delete (ID: {id}): {e}")
        return error_response(f"Database error deleting partnership", 500)
    except AttributeError as ae: # Catch NoneType from get_db_connection in delete
        if "'NoneType' object has no attribute 'cursor'" in str(ae):
            print(f"DB Connection error during partnership delete (ID: {id}): {ae}")
            return error_response("Database connection failed during delete", 500)
        print(f"Unexpected AttributeError during delete (ID: {id}): {ae}")
        return error_response(f"An unexpected error occurred during delete: {ae}", 500)
    except Exception as e:
        print(f"Unexpected error during partnership delete (ID: {id}): {e}")
        return error_response(f"An unexpected error occurred: {e}", 500)
