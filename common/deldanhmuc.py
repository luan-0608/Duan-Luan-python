from ketnoi_db.ketnoidb import connect_db
import mysql.connector

def delete_danhmuc(conn, id_danh_muc):
    """Xóa danh mục theo id"""
    cursor = None
    try:
        cursor = conn.cursor()
        sql = "DELETE FROM danh_muc WHERE id = %s"
        cursor.execute(sql, (id_danh_muc,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"🗑️ Đã xóa danh mục có id = {id_danh_muc}")
            return True
        else:
            print(f"⚠ Không tìm thấy danh mục có id = {id_danh_muc}")
            return False
    except mysql.connector.Error as err:
        print(f"❌ Lỗi delete: {err}")
        return False
    except AttributeError as err:
        print(f"❌ Lỗi kết nối: {err}")
        print("💡 Đảm bảo bạn đã truyền đúng connection object")
        return False
    finally:
        if cursor is not None:
            cursor.close()
