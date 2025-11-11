import sys
import os

# Thêm thư mục gốc vào sys.path để import được các module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ketnoi_db.ketnoidb import connect_db
from common.deldanhmuc import delete_danhmuc
from common.getalldanhmuc import get_all_danhmuc

# Kết nối database một lần
print("📡 Đang kết nối database...")
conn = connect_db()

if conn is None:
    print("❌ Không thể kết nối database. Thoát chương trình.")
    exit(1)

print("✅ Kết nối database thành công!\n")

try:
    while True:
        # Hiển thị danh sách danh mục hiện có
        print("=" * 60)
        print("📋 DANH SÁCH DANH MỤC HIỆN CÓ")
        print("=" * 60)
        
        danhmuc_list = get_all_danhmuc(conn)
        
        if not danhmuc_list:
            print("⚠️  Không còn danh mục nào trong database.")
            print("💡 Hãy thêm danh mục mới trước.\n")
            break
        
        for dm in danhmuc_list:
            print(f"ID: {dm['id']:3} | Tên: {dm['ten_danh_muc']:30} | Mô tả: {dm['mo_ta'] or 'Không có'}")
        
        print("=" * 60)
        
        # Nhập ID cần xóa
        try:
            id_dm = int(input("\nNhập ID danh mục cần XÓA: "))
        except ValueError:
            print("❌ ID phải là số nguyên!")
            continue
        
        # Xác nhận xóa
        xac_nhan = input(f"⚠️  BẠN CHẮC CHẮN MUỐN XÓA danh mục ID={id_dm}? (y/n): ")
        
        if xac_nhan.lower() != "y":
            print("❌ Đã hủy thao tác xóa.")
            continue
        
        # Thực hiện xóa
        delete_danhmuc(conn, id_dm)
        
        con = input("\nTIẾP TỤC XÓA (y) / THOÁT (phím bất kỳ): ")
        if con.lower() != "y":
            break
        
        print("\n")
        
finally:
    # Đóng connection khi thoát
    if conn:
        conn.close()
        print("\n🔌 Đã đóng kết nối database.")