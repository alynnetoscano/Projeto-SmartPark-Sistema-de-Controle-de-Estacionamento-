"""Regras para entrada a saída dos veiculos."""

from config import CAPACIDADE_MAXIMA
from datetime import datetime


def registrar_entrada(ocupadas):
    if not (ocupadas >= 0 and ocupadas < CAPACIDADE_MAXIMA):
        print("\nEntrada recusada: estacionamento lotado ou ocupação invalida.")
        return False

    disponiveis = CAPACIDADE_MAXIMA - (ocupadas + 1)
    print("\nEntrada registrada com sucesso!")
    print(f"Vagas disponiveis: {disponiveis}")
    return True

def registrar_saida(ocupadas):
    if ocupadas <= 0 or ocupadas > CAPACIDADE_MAXIMA:
        print("\nSaida recusada: não há veiculos para retirar.")
        return 0

    while True:
        try:
            horas = int(input("\nDigite as horas de permanencia: "))
        except ValueError:
            print("Valor invalido! Digite um número inteiro, como 2.")
        else:
            if horas <= 0:
                print("Tempo invalido! Informe pelo menos 1 hora.")
            else:
                return horas


def faturamento_total():
    cnn = abrir()
    cursor = cnn.cursor()

    cursor.execute("SELECT COALESCE(SUM(valor), 0), COUNT(*) FROM movimentacoes")
    total, qtd = cursor.fetchone()

    cursor.close()
    cnn.close()
    return float(total), qtd