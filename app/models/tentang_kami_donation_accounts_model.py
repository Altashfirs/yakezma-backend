from app.utils.db import get_db_connection
from mysql.connector import Error

class TentangKamiDonationAccounts:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Tentang_kami_donation_accounts")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Tentang_kami_donation_accounts WHERE id = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def create(data):
        conn = get_db_connection()
        cursor = conn.cursor()
        query = """INSERT INTO Tentang_kami_donation_accounts (bank_name, account_number, bank_logo_url, is_active, created_at, updated_at)
                   VALUES (%s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"""
        try:
            cursor.execute(query, (
                data['bank_name'], data['account_number'], data.get('bank_logo_url'), data.get('is_active', 1)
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
        query = """UPDATE Tentang_kami_donation_accounts SET bank_name = %s, account_number = %s, bank_logo_url = %s,
                   is_active = %s, updated_at = CURRENT_TIMESTAMP WHERE id = %s"""
        try:
            cursor.execute(query, (
                data['bank_name'], data['account_number'], data.get('bank_logo_url'), data.get('is_active', 1), id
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
        cursor.execute("DELETE FROM Tentang_kami_donation_accounts WHERE id = %s", (id,))
        try:
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()