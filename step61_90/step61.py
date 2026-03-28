import mysql.connector
from mysql.connector import Error


def create_database():
    connection = None

    try:
        # 1. MySQL 서버에 접속
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="mysql"
        )

        # cursor:
        # SQL 명령을 MySQL에 전달하는 도구
        cursor = connection.cursor()

        # 2. 데이터베이스 생성
        create_db_sql = "CREATE DATABASE IF NOT EXISTS python200_db"
        cursor.execute(create_db_sql)

        # 3. 생성 결과 확인
        cursor.execute("SHOW DATABASES")

        print("=== 현재 데이터베이스 목록 ===")
        for db in cursor:
            print(db[0])

        print("\n[완료] python200_db 데이터베이스 생성 성공")

    except Error as e:
        print("[오류 발생]")
        print(e)

    finally:
        # connection.is_connected():
        # 현재 MySQL 연결이 살아있는지 확인하는 메서드
        if connection is not None and connection.is_connected():
            connection.close()
            print("\nMySQL 연결 종료")


if __name__ == "__main__":
    create_database()