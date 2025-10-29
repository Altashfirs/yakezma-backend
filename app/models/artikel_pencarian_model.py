from app.utils.db import get_db_connection
from mysql.connector import Error
import uuid

class ArtikelPencarian:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Artikel_pencarian")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Artikel_pencarian WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        id = str(uuid.uuid4())
        query = """INSERT INTO Artikel_pencarian (id, keyword, jumlah_hasil, tanggal_pencarian)
                   VALUES (%s, %s, %s, CURRENT_TIMESTAMP)"""
        try:
            cursor.execute(query, (id, data['keyword'], data['jumlah_hasil']))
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
        query = """UPDATE Artikel_pencarian SET keyword = %s, jumlah_hasil = %s
                   WHERE id = %s"""
        try:
            cursor.execute(query, (data['keyword'], data['jumlah_hasil'], id))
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
        cursor.execute("DELETE FROM Artikel_pencarian WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()