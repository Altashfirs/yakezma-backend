from app.utils.db import get_db_connection
from mysql.connector import Error
import uuid  # Pastikan ini diimpor

class HomeGaleriKegiatan:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM home_galeri_kegiatan")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM home_galeri_kegiatan WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Query ini sekarang sesuai dengan .sql Anda
        query = """INSERT INTO home_galeri_kegiatan 
                   (id, kategori_kegiatan, judul_kegiatan, tanggal_kegiatan, lokasi_kegiatan, 
                   deskripsi_kegiatan, foto_link, status, created_at, updated_at)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
        
        # [PERBAIKAN] ID sekarang dibuat sebagai UUID 36 karakter
        new_id = str(uuid.uuid4())
        
        try:
            # Data yang dimasukkan sekarang sesuai dengan .sql
            cursor.execute(query, (
                new_id,
                data.get('kategori_kegiatan'),
                data.get('judul_kegiatan'),
                data.get('tanggal_kegiatan'),
                data.get('lokasi_kegiatan'),
                data.get('deskripsi_kegiatan'),
                data.get('foto_link'),
                data.get('status', 'Selesai')
            ))
            conn.commit()
            return new_id  # Mengembalikan ID 36 karakter yang baru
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
        
        # Membangun query update secara dinamis
        fields = []
        values = []
        
        if 'judul_kegiatan' in data:
            fields.append("judul_kegiatan = %s")
            values.append(data['judul_kegiatan'])
        if 'kategori_kegiatan' in data:
            fields.append("kategori_kegiatan = %s")
            values.append(data['kategori_kegiatan'])
        if 'lokasi_kegiatan' in data:
            fields.append("lokasi_kegiatan = %s")
            values.append(data['lokasi_kegiatan'])
        if 'tanggal_kegiatan' in data:
            fields.append("tanggal_kegiatan = %s")
            values.append(data['tanggal_kegiatan'])
        if 'deskripsi_kegiatan' in data:
            fields.append("deskripsi_kegiatan = %s")
            values.append(data['deskripsi_kegiatan'])
        if 'foto_link' in data:
            fields.append("foto_link = %s")
            values.append(data['foto_link'])
        if 'status' in data:
            fields.append("status = %s")
            values.append(data['status'])

        if not fields:
            return True # Tidak ada yang diupdate

        query = f"UPDATE home_galeri_kegiatan SET {', '.join(fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        values.append(id)
        
        try:
            cursor.execute(query, tuple(values))
            conn.commit()
            return cursor.rowcount > 0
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
        cursor.execute("DELETE FROM home_galeri_kegiatan WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()