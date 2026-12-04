
from database.connection import get_connection

# Menampilkan semua data siswa
def tampilkan_semua_siswa():
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor(dictionary=True)

        query = """
            SELECT NISN, Nama
            FROM siswa
            ORDER BY Nama ASC
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Menambahkan data siswa
def tambah_siswa(nisn, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO siswa (NISN, Nama)
            VALUES (%s, %s)
        """

        cursor.execute(query, (nisn, nama))
        conn.commit()

        return True

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Mengubah data siswa
def ubah_siswa(nisn, nama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            UPDATE siswa
            SET Nama = %s
            WHERE NISN = %s
        """

        cursor.execute(query, (nama, nisn))
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Menghapus data siswa
def hapus_siswa(nisn):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            DELETE FROM siswa
            WHERE NISN = %s
        """

        cursor.execute(query, (nisn,))
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# Mencari data siswa
def cari_siswa(keyword):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor(dictionary=True)

        query = """
            SELECT NISN, Nama
            FROM siswa
            WHERE NISN LIKE %s OR Nama LIKE %s
            ORDER BY Nama ASC
        """

        parameter = f"%{keyword}%"
        cursor.execute(query, (parameter, parameter))

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()

def hitung_siswa():
    conn = get_connection()

    if conn is None:
            raise Exception("Koneksi database gagal!")

    cursor = None

    try:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM siswa")
            return cursor.fetchone()[0]

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()
