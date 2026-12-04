import hashlib
from database.connection import get_connection


    # MEMBUAT HASH PASSWORD

def buat_hash(password):
        return hashlib.sha256(
            password.encode("utf-8")
        ).hexdigest()


    # MENAMPILKAN SEMUA DATA USER

def tampilkan_semua_user(keyword=""):

        conn = get_connection()

        if conn is None:
            raise Exception("Koneksi database gagal!")

        cursor = None

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT ID_User, Username, Role
                FROM user
                WHERE Username LIKE %s
                OR Role LIKE %s
                ORDER BY ID_User
            """, (
                f"%{keyword}%",
                f"%{keyword}%"
            ))

            return cursor.fetchall()

        finally:
            if cursor is not None:
                cursor.close()

            conn.close()

    # MENAMBAHKAN DATA USER

def tambah_user(username, password, role):

        conn = get_connection()

        if conn is None:
            raise Exception("Koneksi database gagal!")

        cursor = None

        try:
            cursor = conn.cursor()

            password_hash = buat_hash(password)

            cursor.execute("""
                INSERT INTO user
                (Username, Password_Hash, Role)
                VALUES (%s, %s, %s)
            """, (
                username,
                password_hash,
                role
            ))

            conn.commit()

            return True

        except Exception:
            conn.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            conn.close()

    # MENGUBAH DATA USER

def ubah_user(id_user, username, password, role):

            conn = get_connection()

            if conn is None:
                raise Exception("Koneksi database gagal!")

            cursor = None

            try:
                cursor = conn.cursor()

                # Jika password diisi, password ikut diubah
                if password:

                    password_hash = buat_hash(password)

                    cursor.execute("""
                        UPDATE user
                        SET Username = %s,
                            Password_Hash = %s,
                            Role = %s
                        WHERE ID_User = %s
                    """, (
                        username,
                        password_hash,
                        role,
                        id_user
                    ))

                # Jika password kosong, password lama tetap digunakan
                else:

                    cursor.execute("""
                        UPDATE user
                        SET Username = %s,
                            Role = %s
                        WHERE ID_User = %s
                    """, (
                        username,
                        role,
                        id_user
                    ))

                conn.commit()

                return cursor.rowcount > 0

            except Exception:
                conn.rollback()
                raise

            finally:
                if cursor is not None:
                    cursor.close()

                conn.close()

# MENGHAPUS DATA USER

def hapus_user(id_user):

        conn = get_connection()

        if conn is None:
            raise Exception("Koneksi database gagal!")

        cursor = None

        try:
            cursor = conn.cursor()

            cursor.execute("""
                DELETE FROM user
                WHERE ID_User = %s
            """, (id_user,))

            conn.commit()

            return cursor.rowcount > 0

        except Exception:
            conn.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            conn.close()