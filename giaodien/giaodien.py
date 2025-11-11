import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import sys
import os

# Thêm thư mục gốc vào sys.path để import được các module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# ===== HÀM KẾT NỐI MYSQL =====
def connect_db():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',  # đổi thành mật khẩu thật
            database='ql_thuocankhang2'        # đổi thành tên CSDL thật
        )
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Lỗi kết nối", f"Không thể kết nối MySQL: {err}")
        return None

# ===== HÀM LẤY DỮ LIỆU =====
def load_data():
    for item in tree.get_children():
        tree.delete(item)

    conn = connect_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM danh_muc")
        rows = cursor.fetchall()
        for row in rows:
            tree.insert("", "end", values=(row['id'], row['ten_danh_muc'], row['mo_ta']))
        cursor.close()
        conn.close()

# ===== HÀM THÊM DANH MỤC =====
def add_danhmuc():
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()

    if ten == "":
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        sql = "INSERT INTO danh_muc (ten_danh_muc, mo_ta) VALUES (%s, %s)"
        cursor.execute(sql, (ten, mota))
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Thành công", "Đã thêm danh mục")
        load_data()

# ===== HÀM XÓA DANH MỤC =====
def delete_danhmuc():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn 1 danh mục để xóa")
        return
    
    item = tree.item(selected_item)
    id_dm = item['values'][0]

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        sql = "DELETE FROM danh_muc WHERE id = %s"
        cursor.execute(sql, (id_dm,))
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Thành công", "Đã xóa danh mục")
        load_data()

# ===== HÀM CẬP NHẬT DANH MỤC =====
def update_danhmuc():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục để cập nhật")
        return
    
    item = tree.item(selected_item)
    id_dm = item['values'][0]
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()

    if ten == "":
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        sql = "UPDATE danh_muc SET ten_danh_muc = %s, mo_ta = %s WHERE id = %s"
        cursor.execute(sql, (ten, mota, id_dm))
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Thành công", "Đã cập nhật danh mục")
        load_data()

# ===== HÀM SỰ KIỆN CHỌN DÒNG =====
def on_select(event):
    selected_item = tree.selection()
    if selected_item:
        item = tree.item(selected_item)
        entry_ten.delete(0, tk.END)
        entry_ten.insert(0, item['values'][1])
        entry_mota.delete(0, tk.END)
        entry_mota.insert(0, item['values'][2])

# ===== TẠO GIAO DIỆN =====
root = tk.Tk()
root.title("Quản lý Danh Mục")
root.geometry("650x400")

# Khung nhập
frm_input = tk.Frame(root)
frm_input.pack(pady=10)

tk.Label(frm_input, text="Tên danh mục:").grid(row=0, column=0, padx=5, pady=5)
entry_ten = tk.Entry(frm_input, width=40)
entry_ten.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frm_input, text="Mô tả:").grid(row=1, column=0, padx=5, pady=5)
entry_mota = tk.Entry(frm_input, width=40)
entry_mota.grid(row=1, column=1, padx=5, pady=5)

# Khung nút
frm_btn = tk.Frame(root)
frm_btn.pack()

tk.Button(frm_btn, text="Thêm", width=10, command=add_danhmuc).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frm_btn, text="Sửa", width=10, command=update_danhmuc).grid(row=0, column=1, padx=5, pady=5)
tk.Button(frm_btn, text="Xóa", width=10, command=delete_danhmuc).grid(row=0, column=2, padx=5, pady=5)
tk.Button(frm_btn, text="Tải lại", width=10, command=load_data).grid(row=0, column=3, padx=5, pady=5)

# Bảng dữ liệu
columns = ("ID", "Tên danh mục", "Mô tả")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.pack(pady=10)
tree.bind("<<TreeviewSelect>>", on_select)

# Load dữ liệu ban đầu
load_data()

root.mainloop()
