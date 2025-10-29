from app.utils.db import get_db_connection
from mysql.connector import Error
import uuid  # Import uuid for ID generation

class HomeBeritaDanKegiatan:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        # Order by updated_at descending to show newest first
        cursor.execute("SELECT * FROM home_berita_dan_kegiatan ORDER BY updated_at DESC")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM home_berita_dan_kegiatan WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # [UBAH] Query matches SQL schema
        query = """INSERT INTO home_berita_dan_kegiatan 
                   (id, judul, tanggal, lokasi, deskripsi_singkat, 
                   gambar_url, link_berita, kategori, created_at, updated_at)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
        
        # [UBAH] Generate UUID for id (char(36))
        new_id = str(uuid.uuid4())
        
        try:
            # [UBAH] Use correct keys from data dictionary matching SQL columns
            cursor.execute(query, (
                new_id,
                data.get('judul'), # From SQL
                data.get('tanggal'), # From SQL
                data.get('lokasi'), # From SQL
                data.get('deskripsi_singkat'), # From SQL
                data.get('gambar_url'), # From SQL
                data.get('link_berita'), # From SQL
                data.get('kategori') # From SQL
            ))
            conn.commit()
            return new_id # Return the generated UUID
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update(id, data):
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # [UBAH] Build dynamic query based on SQL columns
        fields = []
        values = []
        
        if 'judul' in data:
            fields.append("judul = %s")
            values.append(data['judul'])
        if 'tanggal' in data:
            fields.append("tanggal = %s")
            values.append(data['tanggal'])
        if 'lokasi' in data:
            fields.append("lokasi = %s")
            values.append(data['lokasi'])
        if 'deskripsi_singkat' in data:
            fields.append("deskripsi_singkat = %s")
            values.append(data['deskripsi_singkat'])
        if 'gambar_url' in data: # Only update URL if a new file was uploaded
            fields.append("gambar_url = %s")
            values.append(data['gambar_url'])
        if 'link_berita' in data:
            fields.append("link_berita = %s")
            values.append(data['link_berita'])
        if 'kategori' in data:
            fields.append("kategori = %s")
            values.append(data['kategori'])

        if not fields:
            # If only ID is present, maybe just update timestamp? Or return true.
            # For simplicity, let's assume if no other fields, nothing to update.
             return True # Or update updated_at if desired.

        # Add updated_at and WHERE clause
        query = f"UPDATE home_berita_dan_kegiatan SET {', '.join(fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        values.append(id)
        
        try:
            cursor.execute(query, tuple(values))
            conn.commit()
            return cursor.rowcount > 0 # Check if any row was affected
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        # [UBAH] Query is correct, ensure error handling is robust
        try:
            cursor.execute("DELETE FROM home_berita_dan_kegiatan WHERE id = %s", (id,))
            conn.commit()
            # Check rowcount before returning success
            if cursor.rowcount > 0:
                return True
            else:
                # Optional: Raise an error or return False if ID not found
                # For consistency with PUT, we return rowcount check
                return False 
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()
