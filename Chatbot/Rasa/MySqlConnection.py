import os

import mysql.connector
from mysql.connector import Error

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass


def create_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "ChatboxDb"),
        )
        if connection.is_connected():
            print("Kết nối MySQL thành công!")
    except Error as e:
        print(f"Lỗi khi kết nối MySQL: {e}")
    return connection

def test_select(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM question;")
        rows = cursor.fetchall()
        print("Dữ liệu trong bảng question:")
        for row in rows:
            print(row)
    except Error as e:
        print(f"Lỗi khi truy vấn: {e}")


if __name__ == "__main__":
    conn = create_connection()
    if conn:
        test_select(conn)
        conn.close()
        print("Đã đóng kết nối MySQL.")
