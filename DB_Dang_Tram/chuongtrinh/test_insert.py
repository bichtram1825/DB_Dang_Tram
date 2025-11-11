from common.insert_danhmuc import insert_danhmuc
while True:
    ten=input("Nhap vao ten danh muc: ")
    mota=input("Nhap vao mota: ")
    insert_danhmuc(ten,mota)
    con=input("Tiep tuc y, Thoat thi nhan ky tu bat ky")
    if con!="y":
        break