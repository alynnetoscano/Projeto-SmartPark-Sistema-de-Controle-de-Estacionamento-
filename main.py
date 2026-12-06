# SMARTPARK - SISTEMA DE CONTROLE DE ESTACIONAMENTO| ESPERO QUE GOSTE PROFESOR THIAGO| De Alynne, Gustavo e Matheus

# IMPORTAÇÃO DOS ARQUIVOS PROFESSOR:)
import movimentacao
import relatorios as rel
import metodos as m
from datetime import datetime
from financeiro import (
    calcular_cobranca,
    consultar_faturamento,
    formatar_reais,
    mostrar_comprovante,
    mostrar_tabela_precos
)

from config import (
    CAPACIDADE_MAXIMA,
    TARIFA_HORA,
    HORA_ABERTURA,
    HORA_FECHAMENTO,
    OCUPACAO_INICIAL,
    FATURAMENTO_INICIAL
)

# CORES DO SISTEMA
AMARELO = "\033[33m"
VERMELHO = "\033[31m"
VERDE = "\033[32m"
NORMAL = "\033[0m"

# FAIXA AMARELA DO TÍTULO
def barra(texto):
    print("\n" + AMARELO + "\033[7m" + f" {texto} ".center(40) + NORMAL)

# APRESENTAÇÃO DO SMARTPARK
def boas_vindas():

    barra("SMARTPARK")
    print("     CONTROLE DE ESTACIONAMENTO")
    nome = input("\nOlá, digite seu nome, por favor: ")
    print(f"\nOlá, {nome}! Seja bem-vindo(a) ao SmartPark!")
    print("Facilitando a sua rotina.")

    return nome

# MENU PRINCIPAL
def mostrar_menu(nome, ocupadas):

    disponiveis = CAPACIDADE_MAXIMA - ocupadas

    barra("SMARTPARK")
    print(f"Usuário: {nome}")
    print(VERMELHO + "\n       INFORMAÇÕES IMPORTANTES" + NORMAL)
    print(f"Horário: {HORA_ABERTURA:02d}h às {HORA_FECHAMENTO:02d}h")
    print(f"Vagas disponíveis: {disponiveis}")
    print(f"Tarifa por hora: {formatar_reais(TARIFA_HORA)}")
    print(AMARELO + "\n            MENU PRINCIPAL" + NORMAL)
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("5 - Relatório de movimentações")
    print("6 - Consultar tabela de preços")
    print("0 - Encerrar sistema")


# EXECUÇÃO PRINCIPAL PROFESSOR
def executar():
    ocupadas = OCUPACAO_INICIAL
    entradas = 0
    saidas = 0
    faturamento = FATURAMENTO_INICIAL
    funcionando = True
    horarios_entrada = {}
    nome = boas_vindas()
    while funcionando:

        mostrar_menu(nome, ocupadas)

        try:
            opcao = int(input("\nEscolha uma opção de 0 a 6: "))

        except ValueError:
            print(VERMELHO + "\nERRO! Por favor digite um número valido :)." + NORMAL)

        else:
            if 0 <= opcao <= 6:

                match opcao:

                    case 1:
                        if movimentacao.registrar_entrada(ocupadas):
                            ocupadas += 1
                            entradas += 1
                            placa = input("Qual a placa do carro?: \n")
                            modelo = input("Qual o modelo do carro?: \n")
                            horarios_entrada[placa] = datetime.now()
                            m.inserir_veiculo(placa, modelo)

                    case 2:
                        horas = movimentacao.registrar_saida(ocupadas)
                        if horas > 0:
                            placa = input("Qual a placa do carro que vai sair?: \n")
                            entrada = horarios_entrada.get(placa)
                            if entrada is not None:
                                saida = datetime.now()
                                valor = calcular_cobranca(horas)
                                m.inserir_movimentacao(placa, entrada, saida, valor)
                                ocupadas -= 1
                                saidas += 1
                                faturamento += valor
                                mostrar_comprovante(horas, valor)
                                m.remover_veiculo(placa)
                                del horarios_entrada[placa]
                            else:
                                print("Veículo não encontrado entre as entradas registradas.")
                    case 3:
                        rel.consultar_vagas(ocupadas)
                        print("\nVeículos estacionados agora:")
                        for placa in horarios_entrada:
                            print(placa)

                    case 4:
                        consultar_faturamento(faturamento, saidas)
                        m.mostrar_movimentacao()

                    case 5:
                        rel.relatorio_movimentacoes(
                            entradas,
                            saidas,
                            ocupadas,
                            faturamento)
                        rel.relatorio_movimentacoes(entradas, saidas, ocupadas, faturamento)
                        m.mostrar_movimentacao()

                    case 6:
                        mostrar_tabela_precos()
                    case 0:
                        barra("RESUMO FINAL")
                        print(f"Total de entradas: {entradas}")
                        print(f"Total de saídas: {saidas}")
                        print(f"Veículos estacionados: {ocupadas}")
                        print(f"Faturamento total: {formatar_reais(faturamento)}")
                        print(VERDE + f"\nObrigado por utilizar o SmartPark, {nome}!" + NORMAL)
                        print("Sistema encerrado com sucesso.")
                        funcionando = False
            else:
                print(VERMELHO + "\nOPÇÃO INVÁLIDA! ESCOLHA DE 0 A 6." + NORMAL)
        finally:
            print()
if __name__ == "__main__":
    executar()