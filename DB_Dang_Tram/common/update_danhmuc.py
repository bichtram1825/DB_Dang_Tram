from ketnoidb.ketnoi_mysql import connect_mysql

from mysql.connector import Error
def update_danhmuc(madm, tendm_moi, mota_moi):
    """
    Cập nhật thông tin danh mục theo madm (id_danhmuc)
    """
    connection = None
    try:
        connection = connect_mysql()
        if connection is None:
            return

        cursor = connection.cursor()
        sql = """
        UPDATE danhmuc
        SET ten_danhmuc = %s, mo_ta = %s
        WHERE id = %s
        """
        data = (tendm_moi, mota_moi, madm)
        cursor.execute(sql, data)
        connection.commit()

        if cursor.rowcount > 0:
            print(f"✅ Đã cập nhật danh mục có ID = {madm}")
        else:
            print(f"⚠️ Không tìm thấy danh mục có ID = {madm}")

    except Error as e:
        print(f"❌ Lỗi khi cập nhật danh mục: {e}")

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
            print("🔌 Đã đóng kết nối MySQL.")