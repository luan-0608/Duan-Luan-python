from ketnoi_db.ketnoidb import connect_db
import mysql.connector

def update_danhmuc(conn, id_danh_muc, ten_moi=None, mo_ta_moi=None):
    """Cập nhật tên và/hoặc mô tả danh mục"""
    cursor = None
    try:
        cursor = conn.cursor()
        sql = "UPDATE danh_muc SET ten_danh_muc = %s, mo_ta = %s WHERE id = %s"
        cursor.execute(sql, (ten_moi, mo_ta_moi, id_danh_muc))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"✏️ Đã cập nhật danh mục id={id_danh_muc} thành '{ten_moi}' - Mô tả: {mo_ta_moi}")
            return True
        else:
            print(f"⚠ Không tìm thấy danh mục có id = {id_danh_muc}")
            return False
    except mysql.connector.Error as err:
        print(f"❌ Lỗi update: {err}")
        return False
    except AttributeError as err:
        print(f"❌ Lỗi kết nối: {err}")
        print("💡 Đảm bảo bạn đã truyền đúng connection object")
        return False
    finally:
        if cursor is not None:
            cursor.close()