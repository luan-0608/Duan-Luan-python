from ketnoi_db.ketnoidb import connect_db
import mysql.connector

def get_all_danhmuc(conn):
    """
    Lấy danh sách tất cả danh mục từ bảng danh_muc.
    :param conn: đối tượng kết nối MySQL
    :return: list danh mục dưới dạng dictionary (id, ten_danh_muc, mo_ta)
    """
    cursor = None
    try:
        cursor = conn.cursor(dictionary=True)  # dictionary=True để kết quả là dict
        cursor.execute("SELECT * FROM danh_muc")
        results = cursor.fetchall()
        return results
    except mysql.connector.Error as err:
        print(f"❌ Lỗi khi lấy danh mục: {err}")
        return []
    except AttributeError as err:
        print(f"❌ Lỗi kết nối: {err}")
        print("💡 Đảm bảo bạn đã truyền đúng connection object")
        return []
    finally:
        if cursor is not None:
            cursor.close()
