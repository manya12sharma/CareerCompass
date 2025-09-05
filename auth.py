import bcrypt
from db import get_connection

# ----------------- User Management -----------------

def add_user(name, email, password):
    conn = get_connection()
    cursor = conn.cursor()
    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)", 
                   (name, email, hashed_pw))
    conn.commit()
    conn.close()

def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    user = cursor.fetchone()
    conn.close()

    if user:
        stored_pw = user[3]
        if bcrypt.checkpw(password.encode('utf-8'), stored_pw):
            update_last_login(user[0])
            return user
    return None

def update_last_login(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET last_login=NOW() WHERE user_id=%s", (user_id,))
    conn.commit()
    conn.close()

def update_profile(user_id, name, bio, skills):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET name=%s, bio=%s, skills=%s WHERE user_id=%s", 
                   (name, bio, skills, user_id))
    conn.commit()
    conn.close()

def change_password(user_id, new_password):
    conn = get_connection()
    cursor = conn.cursor()
    hashed_pw = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt())
    cursor.execute("UPDATE users SET password=%s WHERE user_id=%s", (hashed_pw, user_id))
    conn.commit()
    conn.close()

def get_user_by_id(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id=%s", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user
