from app.utils.db import get_db_connection
from mysql.connector import Error

class HomeAboutSections:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM home_about_sections")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM home_about_sections WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # [UBAH] Tambahkan cta_text, cta_url, dan video_caption ke query
        query = """INSERT INTO home_about_sections 
                   (title, description, cta_text, cta_url, video_url, video_caption, is_active, created_at, updated_at)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
        try:
            # [UBAH] Tambahkan data yang sesuai untuk field baru
            cursor.execute(query, (
                data['title'], 
                data.get('description'), 
                data.get('cta_text'),    # Ditambahkan
                data.get('cta_url'),     # Ditambahkan
                data.get('video_url'),
                data.get('video_caption'), # Ditambahkan
                data.get('is_active', 1)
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
        
        # [UBAH] Tambahkan cta_text, cta_url, dan video_caption ke query
        query = """UPDATE home_about_sections SET 
                   title = %s, 
                   description = %s, 
                   cta_text = %s, 
                   cta_url = %s, 
                   video_url = %s, 
                   video_caption = %s, 
                   is_active = %s,
                   updated_at = CURRENT_TIMESTAMP 
                   WHERE id = %s"""
        try:
            # [UBAH] Tambahkan data yang sesuai untuk field baru
            cursor.execute(query, (
                data['title'], 
                data.get('description'), 
                data.get('cta_text'),    # Ditambahkan
                data.get('cta_url'),     # Ditambahkan
                data.get('video_url'),
                data.get('video_caption'), # Ditambahkan
                data.get('is_active', 1), 
                id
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
        cursor.execute("DELETE FROM home_about_sections WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()