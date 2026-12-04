
import mysql.connector
from mysql.connector import Error

try:
    # Koneksi ke MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="snoopy#2707",
        database="db_spmb_bali"
    )

    cursor = conn.cursor()

    # 1. Tabel USER
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS `user` (
        ID_User INT AUTO_INCREMENT PRIMARY KEY,
        Username VARCHAR(50) NOT NULL UNIQUE,
        Password_Hash VARCHAR(255) NOT NULL,
        Role VARCHAR(20) NOT NULL
    ) ENGINE=InnoDB
    """)

    # 2. Tabel SISWA
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS siswa (
        NISN VARCHAR(10) PRIMARY KEY,
        Nama VARCHAR(100) NOT NULL
    ) ENGINE=InnoDB
    """)

    # 3. Tabel JALUR
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jalur (
        ID_Jalur VARCHAR(10) PRIMARY KEY,
        Jalur VARCHAR(50) NOT NULL
    ) ENGINE=InnoDB
    """)

    # 4. Tabel SEKOLAH
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sekolah (
        ID_Sekolah VARCHAR(10) PRIMARY KEY,
        Nama_Sekolah VARCHAR(100) NOT NULL
    ) ENGINE=InnoDB
    """)

    # 5. Tabel STAFF
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS staff (
        ID_Staff INT AUTO_INCREMENT PRIMARY KEY,
        ID_User INT UNIQUE,
        Nama_Staff VARCHAR(100) NOT NULL,

        FOREIGN KEY (ID_User)
            REFERENCES `user`(ID_User)
    ) ENGINE=InnoDB
    """)

    # 6. Tabel PENDAFTARAN
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pendaftaran (
        No_Pendaftaran VARCHAR(25) PRIMARY KEY,
        NISN VARCHAR(10),
        ID_Jalur VARCHAR(10),
        Nilai_Akhir DECIMAL(5,2),
        Tanggal_Pendaftaran DATE,
        Tahun_Ajaran VARCHAR(9),

        FOREIGN KEY (NISN)
            REFERENCES siswa(NISN),

        FOREIGN KEY (ID_Jalur)
            REFERENCES jalur(ID_Jalur)
    ) ENGINE=InnoDB
    """)

    # 7. Tabel PILIHAN_SEKOLAH
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pilihan_sekolah (
        No_Pendaftaran VARCHAR(25),
        ID_Sekolah VARCHAR(10),
        Status_Penerimaan VARCHAR(20),
        ID_Staff INT,
        Tanggal_Verifikasi DATE,

        PRIMARY KEY (No_Pendaftaran, ID_Sekolah),

        FOREIGN KEY (No_Pendaftaran)
            REFERENCES pendaftaran(No_Pendaftaran),

        FOREIGN KEY (ID_Sekolah)
            REFERENCES sekolah(ID_Sekolah),

        FOREIGN KEY (ID_Staff)
            REFERENCES staff(ID_Staff),

        CHECK (
            Status_Penerimaan IS NULL
            OR Status_Penerimaan IN ('Diterima', 'Tidak Diterima')
        )
    ) ENGINE=InnoDB
    """)

    conn.commit()

    print("7 tabel SPMB Bali berhasil dibuat!")

except Error as e:
    print("Terjadi kesalahan:", e)

finally:
    if 'cursor' in locals():
        cursor.close()

    if 'conn' in locals() and conn.is_connected():
        conn.close()
