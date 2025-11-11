# ============== GIAO DIỆN TKINTER ==============
import tkinter as tk
from tkinter import messagebox, ttk
from mysql.connector import Error
import mysql.connector


def on_select(event):
    selected = tree.focus()
    if not selected:
        return

    values = tree.item(selected, "values")

    entry_ten.delete(0, tk.END)
    entry_ten.insert(0, values[1])

    entry_mota.delete(0, tk.END)
    entry_mota.insert(0, values[2])
from common.delete_danhmuc import delete_danhmuc
from common.insert_danhmuc import insert_danhmuc
from common.update_danhmuc import update_danhmuc

root = tk.Tk()
root.title("Quản Lý Danh Mục Sản Phẩm")
root.geometry("700x400")
root.resizable(False, False)

# Frame nhập dữ liệu
frame_input = tk.LabelFrame(root, text="Thông tin danh mục", padx=10, pady=10)
frame_input.pack(fill="x", padx=10, pady=5)

tk.Label(frame_input, text="Tên danh mục:").grid(row=0, column=0, padx=5, pady=2)
entry_ten = tk.Entry(frame_input, width=40)
entry_ten.grid(row=0, column=1, padx=5, pady=2)

tk.Label(frame_input, text="Mô tả:").grid(row=1, column=0, padx=5, pady=2)
entry_mota = tk.Entry(frame_input, width=40)
entry_mota.grid(row=1, column=1, padx=5, pady=2)

# Nút chức năng
frame_btn = tk.Frame(root)
frame_btn.pack(fill="x", padx=10, pady=5)

btn_them = tk.Button(frame_btn, text="➕ Thêm", width=12, )
btn_them.pack(side="left", padx=5)

btn_sua = tk.Button(frame_btn, text="✏️ Sửa", width=12, )
btn_sua.pack(side="left", padx=5)

btn_xoa = tk.Button(frame_btn, text="🗑️ Xóa", width=12, )
btn_xoa.pack(side="left", padx=5)

btn_hienthi = tk.Button(frame_btn, text="🔄 Làm mới", width=12, )
btn_hienthi.pack(side="left", padx=5)

# Bảng hiển thị dữ liệu
frame_table = tk.Frame(root)
frame_table.pack(fill="both", expand=True, padx=10, pady=10)

columns = ("id", "ten_danhmuc", "mo_ta", "ngay_tao")
tree = ttk.Treeview(frame_table, columns=columns, show="headings", height=10)
tree.heading("id", text="Mã DM")
tree.heading("ten_danhmuc", text="Tên danh mục")
tree.heading("mo_ta", text="Mô tả")
tree.heading("ngay_tao", text="Ngày tạo")

tree.column("id", width=70)
tree.column("ten_danhmuc", width=200)
tree.column("mo_ta", width=350)
tree.column("ngay_tao", width=150)
tree.pack(fill="both", expand=True)
tree.bind("<<TreeviewSelect>>", )

# Load dữ liệu ban đầu


root.mainloop()