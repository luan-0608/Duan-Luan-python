from ketnoi_db.ketnoidb import connect_db
import mysql.connector

def insert_danhmuc(conn, ten_danh_muc, mo_ta=None):
    """Thêm danh mục mới vào bảng danh_muc"""
    cursor = None
    try:
        cursor = conn.cursor()
        sql = "INSERT INTO danh_muc (ten_danh_muc, mo_ta) VALUES (%s, %s)"
        cursor.execute(sql, (ten_danh_muc, mo_ta))
        conn.commit()
        print(f"✅ Đã thêm danh mục: {ten_danh_muc} - Mô tả: {mo_ta}")
        return True
    except mysql.connector.Error as err:
        print(f"❌ Lỗi insert: {err}")
        return False
    except AttributeError as err:
        print(f"❌ Lỗi kết nối: {err}")
        print("💡 Đảm bảo bạn đã truyền đúng connection object")
        return False
    finally:
        if cursor is not None:
            cursor.close()
