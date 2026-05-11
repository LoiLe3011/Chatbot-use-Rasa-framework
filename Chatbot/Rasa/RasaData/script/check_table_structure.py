#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os

import mysql.connector
from mysql.connector import Error

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass


def check_table_structure():
    """Kiểm tra cấu trúc bảng responses và utterances"""

    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("RASA_DB_NAME", "rasa_data"),
        )
        cursor = conn.cursor()
        
        # Kiểm tra bảng responses
        print("📋 Cấu trúc bảng responses:")
        cursor.execute("DESCRIBE responses")
        for row in cursor.fetchall():
            print(f"   {row[0]} - {row[1]} - {row[2]} - {row[3]} - {row[4]} - {row[5]}")
        
        print("\n📋 Cấu trúc bảng utterances:")
        cursor.execute("DESCRIBE utterances")
        for row in cursor.fetchall():
            print(f"   {row[0]} - {row[1]} - {row[2]} - {row[3]} - {row[4]} - {row[5]}")
        
    except Error as e:
        print(f"❌ Lỗi MySQL: {e}")
    except Exception as e:
        print(f"❌ Lỗi không xác định: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    check_table_structure()
