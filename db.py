import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="english_app"
    )

def crear_usuario(usuario, contrasena):
    conn = get_connection()
    cursor = conn.cursor()

    hash_contrasena = generate_password_hash(contrasena)

    sql = "INSERT INTO users (usuario, contrasena) VALUES (%s, %s)"
    values = (usuario, hash_contrasena)

    cursor.execute(sql, values)
    conn.commit()

    cursor.close()
    conn.close()


def validar_usuario(usuario, contrasena):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    sql = "SELECT * FROM users WHERE usuario = %s"
    cursor.execute(sql, (usuario,))
    user = cursor.fetchone() #un dict

    cursor.close()
    conn.close()

    if user and check_password_hash(user["contrasena"], contrasena):  # type: ignore
        return user

    return None

def usuario_existe(usuario):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "SELECT id FROM users WHERE usuario = %s"
    cursor.execute(sql, (usuario,))
    resultado = cursor.fetchone()

    cursor.close()
    conn.close()

    return resultado is not None


def guardar_score_usuario(user_id,score,total,difficulty):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO scores (user_id, score, total, difficulty) VALUES (%s, %s, %s, %s)"
    values = (user_id, score, total,difficulty)
    cursor.execute(sql, values)
    conn.commit()
    
    cursor.close()
    conn.close()


def get_user_scores(user_id):
    conn = get_connection() # estudiar
    cursor = conn.cursor(dictionary=True)

    sql = """
        SELECT score, total, difficulty, created_at
        FROM scores
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT 10
    """
    cursor.execute(sql, (user_id,))
    scores = cursor.fetchall()

    cursor.close()
    conn.close()

    return scores
