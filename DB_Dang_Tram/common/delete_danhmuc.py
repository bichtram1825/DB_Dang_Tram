from ketnoidb.ketnoi_mysql import connect_mysql
from mysql.connector import Error

def delete_danhmuc(id):
    try:
        connection = connect_mysql()
        if connection is None:
            return

        cursor = connection.cursor()
        sql = "DELETE FROM danhmuc WHERE id = %s"
        cursor.execute(sql, (id,))
        connection.commit()

        if cursor.rowcount > 0:
            print(f"✅ Đã xóa danh mục có ID = {id}")
        else:
            print(f"⚠️ Không tìm thấy danh mục có ID = {id}")

    except Error as e:
        print("❌ Lỗi khi xóa danh mục:", e)

    finally:
        if connection.rollback():
            cursor.close()
            connection.close()