import sys
import os

# Thêm thư mục gốc vào sys.path để import được các module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ketnoi_db.ketnoidb import connect_db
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
        print("=" * 70)
        print("📋 DANH SÁCH TẤT CẢ DANH MỤC")
        print("=" * 70)
        
        # Lấy tất cả danh mục
        danhmuc_list = get_all_danhmuc(conn)
        
        if not danhmuc_list:
            print("⚠️  Không có danh mục nào trong database.")
            print("💡 Hãy thêm danh mục mới bằng test_insertdanhmuc.py\n")
        else:
            print(f"✅ Tìm thấy {len(danhmuc_list)} danh mục:\n")
            
            # Hiển thị dạng bảng
            print(f"{'ID':<5} | {'TÊN DANH MỤC':<35} | {'MÔ TẢ':<25}")
            print("-" * 70)
            
            for dm in danhmuc_list:
                id_str = str(dm['id'])
                ten_str = dm['ten_danh_muc'][:35]  # Giới hạn 35 ký tự
                mota_str = (dm['mo_ta'] or 'Không có')[:25]  # Giới hạn 25 ký tự
                
                print(f"{id_str:<5} | {ten_str:<35} | {mota_str:<25}")
            
            print("-" * 70)
            print(f"Tổng cộng: {len(danhmuc_list)} danh mục")
        
        print("=" * 70)
        
        # Tùy chọn
        print("\n🔄 Tùy chọn:")
        print("  [1] Làm mới danh sách")
        print("  [2] Hiển thị chi tiết từng danh mục")
        print("  [0] Thoát")
        
        choice = input("\nNhập lựa chọn: ").strip()
        
        if choice == "0":
            break
        elif choice == "1":
            print("\n🔄 Đang làm mới...\n")
            continue
        elif choice == "2":
            if not danhmuc_list:
                print("❌ Không có danh mục để hiển thị chi tiết!")
                continue
            
            print("\n" + "=" * 70)
            print("📄 CHI TIẾT TỪNG DANH MỤC")
            print("=" * 70)
            
            for i, dm in enumerate(danhmuc_list, 1):
                print(f"\n[{i}] Danh mục #{dm['id']}")
                print(f"    Tên: {dm['ten_danh_muc']}")
                print(f"    Mô tả: {dm['mo_ta'] or 'Không có mô tả'}")
                print("-" * 70)
            
            input("\nNhấn Enter để tiếp tục...")
        else:
            print("❌ Lựa chọn không hợp lệ!")
        
        print("\n")
        
finally:
    # Đóng connection khi thoát
    if conn:
        conn.close()
        print("\n🔌 Đã đóng kết nối database.")