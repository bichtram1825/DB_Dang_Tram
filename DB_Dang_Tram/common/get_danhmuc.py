from ketnoidb.ketnoi_mysql import connect_mysql
from mysql.connector import Error

def get_all_danhmuc():
    """
    Lấy danh sách tất cả danh mục từ bảng 'danhmuc'
    """
    connection = None
    try:
        connection = connect_mysql()
        if connection is None:
            return []

        cursor = connection.cursor(dictionary=True)  # trả về kết quả dưới dạng dictionary
        sql = "SELECT id, ten_danhmuc, mo_ta, ngay_tao FROM danhmuc"
        cursor.execute(sql)
        result = cursor.fetchall()

        print("✅ Danh sách danh mục:")
        for row in result:
            print(f"ID: {row['id']}, Tên: {row['ten_danhmuc']}, Mô tả: {row['mo_ta']}, Ngày tạo: {row['ngay_tao']}")

        return result

    except Error as e:
        print(f"❌ Lỗi khi lấy danh sách danh mục:", e)
        return []

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
            print("🔌 Đã đóng kết nối MySQL.")