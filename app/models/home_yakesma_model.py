from app.utils.db import get_db_connection
from mysql.connector import Error
import uuid

class HomeYakesma:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM home_yakesma ORDER BY order_index ASC")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM home_yakesma WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        new_id = str(uuid.uuid4())
        query = """
            INSERT INTO home_yakesma (
                id, title, subtitle, description, main_image_url, main_image_alt,
                additional_images, cta_text, cta_url, background_color,
                order_index, is_active, start_date, end_date,
                created_at, updated_at
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
        """
        try:
            cursor.execute(query, (
                new_id,
                data.get('title'),
                data.get('subtitle'),
                data.get('description'),
                data.get('main_image_url'),
                data.get('main_image_alt'),
                data.get('additional_images'),
                data.get('cta_text'),
                data.get('cta_url'),
                data.get('background_color'),
                data.get('order_index', 0),
                data.get('is_active', 1),
                data.get('start_date'),
                data.get('end_date'),
            ))
            conn.commit()
            return new_id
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
        query = """
            UPDATE home_yakesma
            SET title=%s, subtitle=%s, description=%s, main_image_url=%s, main_image_alt=%s,
                additional_images=%s, cta_text=%s, cta_url=%s, background_color=%s,
                order_index=%s, is_active=%s, start_date=%s, end_date=%s, updated_at=CURRENT_TIMESTAMP
            WHERE id=%s
        """
        try:
            cursor.execute(query, (
                data.get('title'),
                data.get('subtitle'),
                data.get('description'),
                data.get('main_image_url'),
                data.get('main_image_alt'),
                data.get('additional_images'),
                data.get('cta_text'),
                data.get('cta_url'),
                data.get('background_color'),
                data.get('order_index', 0),
                data.get('is_active', 1),
                data.get('start_date'),
                data.get('end_date'),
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
        try:
            cursor.execute("DELETE FROM home_yakesma WHERE id = %s", (id,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()
