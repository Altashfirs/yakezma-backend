from app.utils.db import get_db_connection
from mysql.connector import Error

class Role:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM role")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM role WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """INSERT INTO role (nama_role, created_at, updated_at)
                   VALUES (%s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
        try:
            cursor.execute(query, (data['name'],))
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
        query = """UPDATE role SET name = %s, updated_at = CURRENT_TIMESTAMP WHERE id = %s"""
        try:
            cursor.execute(query, (data['name'], id))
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
        cursor.execute("DELETE FROM role WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()