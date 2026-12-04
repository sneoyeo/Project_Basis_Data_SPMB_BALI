from database.connection import get_connection

conn = get_connection()

if conn is not None:
    print("Database siap digunakan!")
    conn.close()
else:
    print("Database belum terhubung!")