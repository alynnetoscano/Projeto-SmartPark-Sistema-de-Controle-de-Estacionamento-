import mysql.connector


def conectar():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="alynnegirassol19@",
            port=3306,
            database="db_smartpark"
        )
    except mysql.connector.Error as erro:
        print(erro)
        return None
