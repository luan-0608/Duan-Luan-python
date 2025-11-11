# -*- coding: utf-8 -*-
import mysql.connector
import sys

# Thiết lập encoding cho Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def connect_db(host='localhost', user='root', password='', database=''):
    """
    Hàm kết nối MySQL.
    :param host: địa chỉ server MySQL (mặc định localhost)
    :param user: username MySQL
    :param password: mật khẩu MySQL
    :param database: tên cơ sở dữ liệu
    :return: đối tượng connection hoặc None nếu lỗi
    """
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database if database else 'ql_thuocankhang2'
        )
        if conn.is_connected():
            db_name = database if database else 'ql_thuocankhang2'
            print(f"[OK] Ket noi thanh cong toi database: {db_name}")
            return conn
    except mysql.connector.Error as err:
        print(f"[ERROR] Loi ket noi MySQL: {err}")
        return None

