import mysql.connector
from mysql.connector import Error


def create_member_table():
    connection = None

    try:
        # 1. 특정 데이터베이스에 접속
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="mysql",
            database="python200_db"
        )

        cursor = connection.cursor()

        # 2. 회원 테이블 생성 SQL
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS members (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            age INT NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """

        cursor.execute(create_table_sql)

        # 3. 생성된 테이블 확인
        cursor.execute("SHOW TABLES")

        print("=== 현재 테이블 목록 ===")
        for table in cursor:
            print(table[0])

        print("\n[완료] members 테이블 생성 성공")

    except Error as e:
        print("[오류 발생]")
        print(e)

    finally:
        if connection is not None and connection.is_connected():
            connection.close()
            print("\nMySQL 연결 종료")


if __name__ == "__main__":
    create_member_table()