from app.utils.db import get_db_connection

def get_all_tentang_kami_team_members():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Tentang_kami_team_members ORDER BY team_order ASC")
    rows = cursor.fetchall()
    cursor.close()
    return rows

def get_tentang_kami_team_member_by_id(team_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Tentang_kami_team_members WHERE team_id = %s", (team_id,))
    row = cursor.fetchone()
    cursor.close()
    return row

def create_tentang_kami_team_member(data):
    db = get_db_connection()
    cursor = db.cursor()
    sql = """
        INSERT INTO Tentang_kami_team_members
        (team_name, team_title, team_position, team_category, team_photo_url, team_order, team_is_active, team_created_at, team_updated_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
    """
    cursor.execute(sql, (
        data.get('team_name'),
        data.get('team_title'),
        data.get('team_position'),
        data.get('team_category'),
        data.get('team_photo_url'),
        data.get('team_order', 0),
        data.get('team_is_active', 1)
    ))
    db.commit()
    last_id = cursor.lastrowid
    cursor.close()
    return last_id

def update_tentang_kami_team_member(team_id, data):
    db = get_db_connection()
    cursor = db.cursor()
    sql = """
        UPDATE Tentang_kami_team_members
        SET team_name=%s,
            team_title=%s,
            team_position=%s,
            team_category=%s,
            team_photo_url=%s,
            team_order=%s,
            team_is_active=%s,
            team_updated_at=NOW()
        WHERE team_id=%s
    """
    cursor.execute(sql, (
        data.get('team_name'),
        data.get('team_title'),
        data.get('team_position'),
        data.get('team_category'),
        data.get('team_photo_url'),
        data.get('team_order', 0),
        data.get('team_is_active', 1),
        team_id
    ))
    db.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected

def delete_tentang_kami_team_member(team_id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Tentang_kami_team_members WHERE team_id = %s", (team_id,))
    db.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected
