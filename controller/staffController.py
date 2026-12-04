
from database.connection import get_connection


# Mengambil daftar ID User dengan role staff
def ambil_user_staff():
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT ID_User
            FROM user
            WHERE Role = 'staff'
            ORDER BY ID_User
        """)

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Menampilkan seluruh data staff
def tampilkan_semua_staff(keyword=""):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT ID_Staff, ID_User, Nama_Staff
            FROM staff
            WHERE CAST(ID_Staff AS CHAR) LIKE %s
               OR Nama_Staff LIKE %s
            ORDER BY ID_Staff
        """, (f"%{keyword}%", f"%{keyword}%"))

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Menambahkan data staff
def tambah_staff(id_user, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO staff (ID_User, Nama_Staff)
            VALUES (%s, %s)
        """, (id_user, nama))

        conn.commit()
        return True

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Mengubah data staff
def ubah_staff(id_staff, id_user, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE staff
            SET ID_User = %s,
                Nama_Staff = %s
            WHERE ID_Staff = %s
        """, (id_user, nama, id_staff))

        conn.commit()
        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Menghapus data staff
def hapus_staff(id_staff):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM staff
            WHERE ID_Staff = %s
        """, (id_staff,))

        conn.commit()
        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()
