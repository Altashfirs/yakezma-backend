from app.utils.db import get_db_connection

def get_all_tentang_kami_profile():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Tentang_kami_Profile ORDER BY `order` ASC")
    rows = cursor.fetchall()
    cursor.close()
    return rows

def get_tentang_kami_profile_by_id(id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Tentang_kami_Profile WHERE id = %s", (id,))
    row = cursor.fetchone()
    cursor.close()
    return row

def create_tentang_kami_profile(data):
    db = get_db_connection()
    cursor = db.cursor()
    sql = """
        INSERT INTO Tentang_kami_Profile
        (title, subtitle, description, image_url, `order`, is_active, created_at, updated_at)
        VALUES (%s, %s, %s, %s, %s, %s, NOW(), NOW())
    """
    cursor.execute(sql, (
        data.get('title'),
        data.get('subtitle'),
        data.get('description'),
        data.get('image_url'),
        data.get('order', 0),
        data.get('is_active', 1)
    ))
    db.commit()
    last_id = cursor.lastrowid
    cursor.close()
    return last_id

def update_tentang_kami_profile(id, data):
    db = get_db_connection()
    cursor = db.cursor()
    sql = """
        UPDATE Tentang_kami_Profile
        SET title=%s,
            subtitle=%s,
            description=%s,
            image_url=%s,
            `order`=%s,
            is_active=%s,
            updated_at=NOW()
        WHERE id=%s
    """
    cursor.execute(sql, (
        data.get('title'),
        data.get('subtitle'),
        data.get('description'),
        data.get('image_url'),
        data.get('order', 0),
        data.get('is_active', 1),
        id
    ))
    db.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected

def delete_tentang_kami_profile(id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Tentang_kami_Profile WHERE id = %s", (id,))
    db.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected
