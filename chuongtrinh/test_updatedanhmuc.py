import sys
import os

# Thêm thư mục gốc vào sys.path để import được các module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ketnoi_db.ketnoidb import connect_db
from common.updatedanhmuc import update_danhmuc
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
            print("⚠️  Chưa có danh mục nào trong database.")
            print("💡 Hãy thêm danh mục trước khi cập nhật.\n")
            break
        
        for dm in danhmuc_list:
            print(f"ID: {dm['id']:3} | Tên: {dm['ten_danh_muc']:30} | Mô tả: {dm['mo_ta'] or 'Không có'}")
        
        print("=" * 60)
        
        # Nhập thông tin cập nhật
        try:
            id_dm = int(input("\nNhập ID danh mục cần cập nhật: "))
        except ValueError:
            print("❌ ID phải là số nguyên!")
            continue
        
        ten_moi = input("Tên mới (Enter để giữ nguyên): ").strip()
        mota_moi = input("Mô tả mới (Enter để giữ nguyên): ").strip()
        
        # Nếu cả 2 đều trống thì bỏ qua
        if not ten_moi and not mota_moi:
            print("⚠️  Không có thông tin nào để cập nhật!")
            continue
        
        # Nếu không nhập thì để None
        ten_moi = ten_moi if ten_moi else None
        mota_moi = mota_moi if mota_moi else None
        
        # Thực hiện cập nhật
        update_danhmuc(conn, id_dm, ten_moi, mota_moi)
        
        con = input("\nTIẾP TỤC (y) / THOÁT (phím bất kỳ): ")
        if con.lower() != "y":
            break
        
        print("\n")
        
finally:
    # Đóng connection khi thoát
    if conn:
        conn.close()
        print("\n🔌 Đã đóng kết nối database.")