from database.connection import get_connection


# ==========================================
# MENGAMBIL PILIHAN DROPDOWN
# ==========================================

def ambil_pilihan_sekolah():
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT No_Pendaftaran FROM pendaftaran ORDER BY No_Pendaftaran"
        )
        pendaftaran = [row[0] for row in cursor.fetchall()]

        cursor.execute(
            "SELECT ID_Sekolah FROM sekolah ORDER BY ID_Sekolah"
        )
        sekolah = [row[0] for row in cursor.fetchall()]

        cursor.execute(
            "SELECT ID_Staff FROM staff ORDER BY ID_Staff"
        )
        staff = [str(row[0]) for row in cursor.fetchall()]

        return pendaftaran, sekolah, staff

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# ==========================================
# MENAMPILKAN DAN MENCARI DATA
# ==========================================

def tampilkan_pilihan_sekolah(keyword=""):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT No_Pendaftaran, ID_Sekolah,
                   Status_Penerimaan, ID_Staff,
                   Tanggal_Verifikasi
            FROM pilihan_sekolah
            WHERE No_Pendaftaran LIKE %s
               OR ID_Sekolah LIKE %s
            ORDER BY No_Pendaftaran
        """

        parameter = f"%{keyword}%"

        cursor.execute(query, (parameter, parameter))

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


# ==========================================
# MENAMBAHKAN PILIHAN SEKOLAH
# ==========================================

def tambah_pilihan_sekolah(data):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO pilihan_sekolah
            (No_Pendaftaran, ID_Sekolah,
             Status_Penerimaan, ID_Staff,
             Tanggal_Verifikasi)
            VALUES (%s, %s, %s, %s, %s)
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


# ==========================================
# MENGEDIT PILIHAN SEKOLAH
# ==========================================

def ubah_pilihan_sekolah(data, data_lama):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            UPDATE pilihan_sekolah
            SET Status_Penerimaan = %s,
                ID_Staff = %s,
                Tanggal_Verifikasi = %s
            WHERE No_Pendaftaran = %s
              AND ID_Sekolah = %s
        """

        cursor.execute(
            query,
            (
                data[2],
                data[3],
                data[4],
                data_lama[0],
                data_lama[1]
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


# ==========================================
# MENGHAPUS PILIHAN SEKOLAH
# ==========================================

def hapus_pilihan_sekolah(data):
    conn = get_connection()

    if conn is None:
        raise Exception("Koneksi database gagal!")

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            DELETE FROM pilihan_sekolah
            WHERE No_Pendaftaran = %s
              AND ID_Sekolah = %s
        """

        cursor.execute(query, data)
        conn.commit()

        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        conn.close()