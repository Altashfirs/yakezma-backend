from app.utils.db import get_db_connection
from mysql.connector import Error

class Banner:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM banner")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM banner WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """INSERT INTO banner (judul, alias, deskripsi, url, gambar, status, created_at, created_by, updated_at, updated_by)
                   VALUES (%s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, %s, CURRENT_TIMESTAMP, %s)"""
        try:
            cursor.execute(query, (
                data['judul'], data['alias'], data['deskripsi'], data['url'], data['gambar'], 
                data.get('status', 'aktif'), data['created_by'], data['updated_by']
            ))
            conn.commit()
            return cursor.lastrowid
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
        query = """UPDATE banner SET judul = %s, alias = %s, deskripsi = %s, url = %s, gambar = %s, 
                   status = %s, updated_at = CURRENT_TIMESTAMP, updated_by = %s WHERE id = %s"""
        try:
            cursor.execute(query, (
                data['judul'], data['alias'], data['deskripsi'], data['url'], data['gambar'], 
                data.get('status', 'aktif'), data['updated_by'], id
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
        cursor.execute("DELETE FROM banner WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()