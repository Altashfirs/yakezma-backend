from app.utils.db import get_db

def get_all_tentang_kami_wakaf_sections():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Tentang_kami_wakaf_sections ORDER BY `order` ASC")
    rows = cursor.fetchall()
    cursor.close()
    return rows

def get_tentang_kami_wakaf_section_by_id(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Tentang_kami_wakaf_sections WHERE id = %s", (id,))
    row = cursor.fetchone()
    cursor.close()
    return row

def create_tentang_kami_wakaf_section(data):
    db = get_db()
    cursor = db.cursor()
    sql = """
        INSERT INTO Tentang_kami_wakaf_sections
        (title, description, highlight_text, image_url, background_color, `order`, is_active, created_at, updated_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
    """
    cursor.execute(sql, (
        data.get('title'),
        data.get('description'),
        data.get('highlight_text'),
        data.get('image_url'),
        data.get('background_color'),
        data.get('order', 0),
        data.get('is_active', 1)
    ))
    db.commit()
    last_id = cursor.lastrowid
    cursor.close()
    return last_id

def update_tentang_kami_wakaf_section(id, data):
    db = get_db()
    cursor = db.cursor()
    sql = """
        UPDATE Tentang_kami_wakaf_sections
        SET title=%s,
            description=%s,
            highlight_text=%s,
            image_url=%s,
            background_color=%s,
            `order`=%s,
            is_active=%s,
            updated_at=NOW()
        WHERE id=%s
    """
    cursor.execute(sql, (
        data.get('title'),
        data.get('description'),
        data.get('highlight_text'),
        data.get('image_url'),
        data.get('background_color'),
        data.get('order', 0),
        data.get('is_active', 1),
        id
    ))
    db.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected

def delete_tentang_kami_wakaf_section(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Tentang_kami_wakaf_sections WHERE id = %s", (id,))
    db.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected
