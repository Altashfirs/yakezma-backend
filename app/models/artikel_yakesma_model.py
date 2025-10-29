from app.utils.db import get_db_connection
from mysql.connector import Error

class ArtikelYakesma:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Artikel_yakesma")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Artikel_yakesma WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """INSERT INTO Artikel_yakesma (gambar, judul_artikel, tanggal, penulis, deskripsi, konten, link_baca, created_at, updated_at, deskripsi2, deskripsi3, deskripsi4, deskripsi5, deskripsi6, deskripsi7, status)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP, %s, %s, %s, %s, %s, %s, %s)"""
        try:
            cursor.execute(query, (
                data['gambar'], data['judul_artikel'], data['tanggal'], data['penulis'], data.get('deskripsi'),
                data.get('konten'), data.get('link_baca'), data.get('deskripsi2'), data.get('deskripsi3'),
                data.get('deskripsi4'), data.get('deskripsi5'), data.get('deskripsi6'), data.get('deskripsi7'),
                data['status']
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
        query = """UPDATE Artikel_yakesma SET gambar = %s, judul_artikel = %s, tanggal = %s, penulis = %s, deskripsi = %s,
                   konten = %s, link_baca = %s, deskripsi2 = %s, deskripsi3 = %s, deskripsi4 = %s, deskripsi5 = %s,
                   deskripsi6 = %s, deskripsi7 = %s, status = %s, updated_at = CURRENT_TIMESTAMP WHERE id = %s"""
        try:
            cursor.execute(query, (
                data['gambar'], data['judul_artikel'], data['tanggal'], data['penulis'], data.get('deskripsi'),
                data.get('konten'), data.get('link_baca'), data.get('deskripsi2'), data.get('deskripsi3'),
                data.get('deskripsi4'), data.get('deskripsi5'), data.get('deskripsi6'), data.get('deskripsi7'),
                data['status'], id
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
        cursor.execute("DELETE FROM Artikel_yakesma WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()