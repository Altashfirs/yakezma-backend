from app.utils.db import get_db_connection
from mysql.connector import Error

class DownloadAnnualReports:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Download_annual_reports")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Download_annual_reports WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """INSERT INTO Download_annual_reports (title, description, year, cover_image_url, file_url, `order`, is_active, created_at, updated_at)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
        try:
            cursor.execute(query, (
                data['title'], data.get('description'), data['year'], data.get('cover_image_url'),
                data.get('file_url'), data.get('order', 0), data.get('is_active', 1)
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
        query = """UPDATE Download_annual_reports SET title = %s, description = %s, year = %s, cover_image_url = %s,
                   file_url = %s, `order` = %s, is_active = %s, updated_at = CURRENT_TIMESTAMP WHERE id = %s"""
        try:
            cursor.execute(query, (
                data['title'], data.get('description'), data['year'], data.get('cover_image_url'),
                data.get('file_url'), data.get('order', 0), data.get('is_active', 1), id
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
        cursor.execute("DELETE FROM Download_annual_reports WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()