from app.utils.db import get_db_connection
from mysql.connector import Error
import uuid

class ArtikelGambar:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM artikel_gambar")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM artikel_gambar WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        id = str(uuid.uuid4())
        query = """INSERT INTO artikel_gambar (id, gambar, judul, deskripsi, tanggal_penerbitan, link, created_at, updated_at)
                   VALUES (%s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
        try:
            cursor.execute(query, (
                id, data['gambar'], data['judul'], data.get('deskripsi'), 
                data.get('tanggal_penerbitan'), data.get('link')
            ))
            conn.commit()
            return id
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
        query = """UPDATE artikel_gambar SET gambar = %s, judul = %s, deskripsi = %s, 
                   tanggal_penerbitan = %s, link = %s, updated_at = CURRENT_TIMESTAMP 
                   WHERE id = %s"""
        try:
            cursor.execute(query, (
                data['gambar'], data['judul'], data.get('deskripsi'), 
                data.get('tanggal_penerbitan'), data.get('link'), id
            ))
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
        cursor.execute("DELETE FROM artikel_gambar WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()