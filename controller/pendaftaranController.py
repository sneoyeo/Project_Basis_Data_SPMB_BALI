from database.connection import get_connection


# MENAMPILKAN DAN MENCARI PENDAFTARAN

def tampilkan_semua_pendaftaran(keyword=""):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT No_Pendaftaran, NISN, ID_Jalur,
                   Nilai_Akhir, Tanggal_Pendaftaran,
                   Tahun_Ajaran
            FROM pendaftaran
            WHERE No_Pendaftaran LIKE %s
               OR NISN LIKE %s
            ORDER BY Tanggal_Pendaftaran DESC
        """

        parameter = f"%{keyword}%"
        cursor.execute(query, (parameter, parameter))

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()

# MENGAMBIL PILIHAN DROPDOWN

def ambil_pilihan_pendaftaran():
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT NISN FROM siswa ORDER BY NISN"
        )
        nisn = [row[0] for row in cursor.fetchall()]

        cursor.execute(
            "SELECT ID_Jalur FROM jalur ORDER BY ID_Jalur"
        )
        jalur = [row[0] for row in cursor.fetchall()]

        return nisn, jalur

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()

# MENAMBAHKAN PENDAFTARAN

def tambah_pendaftaran(data):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO pendaftaran
            (No_Pendaftaran, NISN, ID_Jalur,
             Nilai_Akhir, Tanggal_Pendaftaran,
             Tahun_Ajaran)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, data)
        conn.commit()

        return True

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()

# MENGEDIT PENDAFTARAN

def ubah_pendaftaran(data, no_lama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            UPDATE pendaftaran
            SET NISN = %s,
                ID_Jalur = %s,
                Nilai_Akhir = %s,
                Tanggal_Pendaftaran = %s,
                Tahun_Ajaran = %s
            WHERE No_Pendaftaran = %s
        """

        cursor.execute(
            query,
            (
                data[1], data[2], data[3],
                data[4], data[5], no_lama
            )
        )

        conn.commit()
        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()

# MENGHAPUS PENDAFTARAN

def hapus_pendaftaran(no_pendaftaran):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            DELETE FROM pendaftaran
            WHERE No_Pendaftaran = %s
        """

        cursor.execute(query, (no_pendaftaran,))
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()