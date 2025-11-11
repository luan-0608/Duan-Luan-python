import sys
import os

# Thêm thư mục gốc vào sys.path để import được các module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ketnoi_db.ketnoidb import connect_db
from common.insertdanhmuc import insert_danhmuc

# Kết nối database một lần
print("📡 Đang kết nối database...")
conn = connect_db()

if conn is None:
    print("❌ Không thể kết nối database. Thoát chương trình.")
    exit(1)

print("✅ Kết nối database thành công!\n")

try:
    while True:
        tendm = input("Tên danh mục: ")
        mota = input("Mô tả: ")
        
        # Truyền connection object vào hàm
        insert_danhmuc(conn, tendm, mota)
        
        con = input("\nTIẾP TỤC (y) / THOÁT (phím bất kỳ): ")
        if con.lower() != "y":
            break
finally:
    # Đóng connection khi thoát
    if conn:
        conn.close()
        print("\n🔌 Đã đóng kết nối database.")
