from database.connection import get_connection


def tampilkan_semua_sekolah(keyword=""):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT ID_Sekolah, Nama_Sekolah
            FROM sekolah
            WHERE ID_Sekolah LIKE %s
               OR Nama_Sekolah LIKE %s
            ORDER BY ID_Sekolah
        """

        parameter = f"%{keyword}%"
        cursor.execute(query, (parameter, parameter))

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def tambah_sekolah(id_sekolah, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO sekolah (ID_Sekolah, Nama_Sekolah)
            VALUES (%s, %s)
        """

        cursor.execute(query, (id_sekolah, nama))
        conn.commit()

        return True

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def ubah_sekolah(id_sekolah, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            UPDATE sekolah
            SET Nama_Sekolah = %s
            WHERE ID_Sekolah = %s
        """

        cursor.execute(query, (nama, id_sekolah))
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def hapus_sekolah(id_sekolah):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            DELETE FROM sekolah
            WHERE ID_Sekolah = %s
        """

        cursor.execute(query, (id_sekolah,))
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()