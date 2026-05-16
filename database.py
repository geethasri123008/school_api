import mysql.connector

conn = None
cursor = None

try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="root",
        database="school_db"
    )

    cursor = conn.cursor(dictionary=True)

    print("Database Connected")

except Exception as e:
    print("Database Error:", e)