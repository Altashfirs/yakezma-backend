from app.utils.db import get_db_connection
from mysql.connector import Error
import uuid # Import uuid

class HomePartnerships:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        # Handle potential connection error
        if conn is None:
            raise Error("Database connection could not be established in get_all.")
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id, nama_mitra, logo_url, created_at, updated_at FROM home_partnerships") # Select specific columns
            result = cursor.fetchall()
            return result
        except Error as e:
            # Log error or handle appropriately
            print(f"Error in get_all: {e}")
            raise e # Re-raise the exception to be caught by the route
        finally:
            cursor.close()
            conn.close()


    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        # Handle potential connection error
        if conn is None:
            raise Error(f"Database connection could not be established in get_by_id for ID {id}.")
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id, nama_mitra, logo_url, created_at, updated_at FROM home_partnerships WHERE id = %s", (id,))
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"Error in get_by_id for ID {id}: {e}")
            raise e
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create(data):
        conn = get_db_connection()
         # Handle potential connection error
        if conn is None:
            raise Error("Database connection could not be established in create.")
        cursor = conn.cursor()
        
        # [UBAH] Query matches SQL schema (id, nama_mitra, logo_url)
        query = """INSERT INTO home_partnerships (id, nama_mitra, logo_url, created_at, updated_at)
                   VALUES (%s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
                   
        # [UBAH] Generate char(36) UUID
        new_id = str(uuid.uuid4())
        
        try:
             # [UBAH] Use correct fields from data dictionary
            cursor.execute(query, (
                new_id,
                data.get('nama_mitra'), # Expect 'nama_mitra' from routes
                data.get('logo_url')    # logo_url is provided by routes after upload
                # 'link' and 'is_active' removed
            ))
            conn.commit()
            return new_id # Return the generated UUID
        except Error as e:
            conn.rollback()
            print(f"Error in create: {e}")
            raise e
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update(id, data):
        conn = get_db_connection()
         # Handle potential connection error
        if conn is None:
            raise Error(f"Database connection could not be established in update for ID {id}.")
        cursor = conn.cursor()
        
        # Build query dynamically based on provided data
        fields = []
        values = []
        
        if 'nama_mitra' in data:
            fields.append("nama_mitra = %s")
            values.append(data['nama_mitra'])
        if 'logo_url' in data: # Only update logo if a new one was uploaded
            fields.append("logo_url = %s")
            values.append(data['logo_url'])
        # 'link' and 'is_active' removed

        if not fields:
             return True # Nothing to update

        # Construct the final query
        query = f"UPDATE home_partnerships SET {', '.join(fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        values.append(id)
        
        try:
            cursor.execute(query, tuple(values))
            conn.commit()
            return cursor.rowcount > 0 # Returns True if rows were affected, False otherwise
        except Error as e:
            conn.rollback()
            print(f"Error in update for ID {id}: {e}")
            raise e
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        # Handle potential connection error
        if conn is None:
            raise Error(f"Database connection could not be established in delete for ID {id}.")
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM home_partnerships WHERE id = %s", (id,))
            conn.commit()
            return cursor.rowcount > 0 # True if deleted, False if not found
        except Error as e:
            conn.rollback()
            print(f"Error in delete for ID {id}: {e}")
            raise e
        finally:
            cursor.close()
            conn.close()
