import conexao as c
def abrir():
    return c.conectar()

def inserir_veiculo(placa, modelo):
    cnn = abrir()
    cursor = cnn.cursor()
    sql = "INSERT INTO veiculos (placa, modelo) VALUES (%s, %s)"
    cursor.execute(sql, (placa, modelo))
    cnn.commit()
    cursor.close()
    cnn.close()

def remover_veiculo(placa):
    cnn = abrir()
    cursor = cnn.cursor()
    sql = "DELETE FROM veiculos WHERE placa = %s"
    cursor.execute(sql, (placa,))
    cnn.commit()
    cursor.close()
    cnn.close()

def inserir_movimentacao(placa, entrada, saida, valor):
    cnn = abrir()
    cursor = cnn.cursor()
    sql = "SELECT modelo FROM veiculos WHERE placa = %s LIMIT 1"
    cursor.execute(sql, (placa,))
    linha = cursor.fetchone()

    if linha is None:
        modelo = ""
    else:
        modelo = linha[0]
    sql = "INSERT INTO movimentacoes (placa, modelo, entrada, saida, valor) VALUES (%s, %s, %s, %s, %s)"
    valores = (placa, modelo, entrada, saida, valor)
    cursor.execute(sql, valores)
    cnn.commit()
    cursor.close()
    cnn.close()

def mostrar_veiculo():
    cnn = abrir()
    cursor = cnn.cursor()
    cursor.execute("SELECT placa, modelo FROM veiculos")
    for linha in cursor.fetchall():
        print(linha)
    cursor.close()
    cnn.close()

def mostrar_movimentacao():
    cnn = abrir()
    cursor = cnn.cursor()
    cursor.execute("SELECT id_movimentacao, placa, modelo, entrada, saida, valor FROM movimentacoes")
    print("\nID | PLACA | MODELO | ENTRADA | SAÍDA | VALOR")
    for id_mov, placa, modelo, entrada, saida, valor in cursor.fetchall():
        print(f"{id_mov} | {placa} | {modelo} | {entrada:%d/%m/%Y %H:%M} | {saida:%d/%m/%Y %H:%M} | R$ {valor:.2f}")

    cursor.close()
    cnn.close()