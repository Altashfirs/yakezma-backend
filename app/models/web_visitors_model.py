from app.utils.db import get_db_connection
from datetime import datetime

class WebVisitorModel:
    @staticmethod
    def insert(ip, location, user_agent):
        conn = get_db_connection()
        cursor = conn.cursor()
        now = datetime.now()

        query = """
            INSERT INTO web_visitors (ip, location, user_agent, created_at)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (ip, location, user_agent, now))
        conn.commit()
        conn.close()

    @staticmethod
    def get_all():
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, ip_address, user_agent, DATE(created_at) AS visit_date, created_at
            FROM web_visitors
            ORDER BY created_at DESC
        """)
        rows = cursor.fetchall()
        conn.close()

        result = []
        for row in rows:
            result.append({
                "id": row[0],
                "ip_address": row[1],
                "user_agent": row[2],
                "visit_date": row[3].isoformat() if row[3] else None,
                "created_at": row[4].isoformat() if row[4] else None,
            })
        return result
