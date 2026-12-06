import mysql.connector
import config_banco as config

def conectar():
    try:
        return mysql.connector.connect(
            host=config.HOST,
            user=config.USUARIO,
            password=config.SENHA,
            database=config.BANCO
        )
    except mysql.connector.Error as erro:
        print(erro)
        return None
