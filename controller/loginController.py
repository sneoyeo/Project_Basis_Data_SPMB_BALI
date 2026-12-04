import hashlib
from database.connection import get_connection

def cek_login(username, password):
    conn = get_connection()

    if conn is None:
        raise Exception("Tidak dapat terhubung ke database!")

    cursor = None

    try:
        cursor = conn.cursor(dictionary=True)

        query = """
            SELECT ID_User, Username, Password_Hash, Role
            FROM user
            WHERE Username = %s
        """

        cursor.execute(query, (username,))
        data = cursor.fetchone()

        if data is None:
            return {
                "status": False,
                "pesan": "Username tidak ditemukan!"
            }

        password_hash = hashlib.sha256(
            password.encode("utf-8")
        ).hexdigest()

        if password_hash != data["Password_Hash"]:
            return {
                "status": False,
                "pesan": "Password yang dimasukkan salah!"
            }

        return {
            "status": True,
            "pesan": "Login berhasil!",
            "data": data
        }

    finally:
        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()