import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="snoopy#2707"
)

cursor = conn.cursor()

cursor.execute(
    "CREATE DATABASE IF NOT EXISTS db_spmb_bali"
)

print("Database SPMB Bali berhasil dibuat!")

cursor.close()
conn.close()
