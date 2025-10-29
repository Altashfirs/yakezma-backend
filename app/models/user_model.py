from app.utils.db import get_db_connection
from mysql.connector import Error
import uuid
import hashlib

class User:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        if conn is None:
            raise Exception("Database connection is None")
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id, id_role, nama, email, hp, alamat, kode_referal, subscribe, foto, created_at, created_by, updated_at, updated_by FROM user")
            result = cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        if conn is None:
            raise Exception("Database connection is None")
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id, id_role, nama, email, hp, alamat, kode_referal, subscribe, foto, created_at, created_by, updated_at, updated_by FROM user WHERE id = %s", (id,))
            result = cursor.fetchone()
        finally:
            cursor.close()
            conn.close()
        return result

    @staticmethod
    def get_by_email(email):
        conn = get_db_connection()
        if conn is None:
            raise Exception("Database connection is None")
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM user WHERE email = %s", (email,))
            result = cursor.fetchone()
        finally:
            cursor.close()
            conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        if conn is None:
            raise Exception("Database connection is None")
        cursor = conn.cursor(dictionary=True)
        hashed_password = hashlib.md5(data['password'].encode()).hexdigest()
        query = """INSERT INTO user (id_role, nama, email, password, hp, alamat, kode_referal, subscribe, foto, created_at, created_by, updated_at, updated_by)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, %s, CURRENT_TIMESTAMP, %s)"""
        try:
            cursor.execute(query, (
                data['id_role'], data['nama'], data['email'], hashed_password, data['hp'], 
                data['alamat'], data.get('kode_referal', ''), data.get('subscribe', 0), 
                data.get('foto', 'default.png'), data.get('created_by', ''), data.get('updated_by', '')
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
        if conn is None:
            raise Exception("Database connection is None")
        cursor = conn.cursor()
        query = """UPDATE user SET id_role = %s, nama = %s, email = %s, hp = %s, alamat = %s, 
                   kode_referal = %s, subscribe = %s, foto = %s, updated_at = CURRENT_TIMESTAMP, 
                   updated_by = %s WHERE id = %s"""
        try:
            cursor.execute(query, (
                data['id_role'], data['nama'], data['email'], data['hp'], data['alamat'], 
                data.get('kode_referal', ''), data.get('subscribe', 0), data.get('foto', 'default.png'), 
                data.get('updated_by', ''), id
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
    def update_password(id, password):
        conn = get_db_connection()
        if conn is None:
            raise Exception("Database connection is None")
        cursor = conn.cursor()
        hashed_password = hashlib.md5(password.encode()).hexdigest()
        query = "UPDATE user SET password = %s, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        try:
            cursor.execute(query, (hashed_password, id))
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
        if conn is None:
            raise Exception("Database connection is None")
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM user WHERE id = %s", (id,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()