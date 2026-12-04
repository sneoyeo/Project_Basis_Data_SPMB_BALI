
from database.connection import get_connection


def tampilkan_semua_jalur(keyword=""):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT ID_Jalur, Jalur
            FROM jalur
            WHERE ID_Jalur LIKE %s
               OR Jalur LIKE %s
            ORDER BY ID_Jalur
        """

        parameter = f"%{keyword}%"
        cursor.execute(query, (parameter, parameter))

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def tambah_jalur(id_jalur, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO jalur (ID_Jalur, Jalur)
            VALUES (%s, %s)
        """

        cursor.execute(query, (id_jalur, nama))
        conn.commit()

        return True

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def ubah_jalur(id_jalur, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            UPDATE jalur
            SET Jalur = %s
            WHERE ID_Jalur = %s
        """

        cursor.execute(query, (nama, id_jalur))
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def hapus_jalur(id_jalur):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            DELETE FROM jalur
            WHERE ID_Jalur = %s
        """

        cursor.execute(query, (id_jalur,))
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()
