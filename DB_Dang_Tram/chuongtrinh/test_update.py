from common.update_danhmuc import update_danhmuc

while True:
    madm=input("Nhap vao ma danh muc:")
    ten=input("Nhap vao ten danh muc: ")
    mota=input("Nhap vao mota: ")
    update_danhmuc(madm,ten,mota)
    con=input("Tiep tuc y, Thoat thi nhan ky tu bat ky")
    if con!="y":
        break