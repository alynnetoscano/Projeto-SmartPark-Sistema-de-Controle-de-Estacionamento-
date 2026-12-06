
# Projeto-SmartPark-Sistema-de-Controle-de-Estacionamento-Atualizado 2.0
# SmartPark — Sistema de Controle de Estacionamento

Projeto Fase 02 da disciplina **Programação Estruturada em Python**.
Sistema de terminal que controla entrada e saída de veículos, ocupação das vagas, cobrança e faturamento.

## Integrantes
- Alynne Toscano Vasconcelos
- Gustavo de Oliveira Cavalcante
- Matheus Alves Azevedo Cavalcanti Machado

## Funcionalidades
- Registrar entrada de veículo (bloqueia quando lotado)
- Registrar saída com cálculo de cobrança e comprovante
- Consultar vagas disponíveis e taxa de ocupação
- Consultar faturamento, nº de saídas e valor médio
- Relatório de movimentações
- Tabela de preços (simulação de 1 a 5 horas)
- Encerramento com resumo final

## Requisitos
- Python 3.15.2 ou superior (usa `match...case`)
- Nenhuma biblioteca externa
- Utilizei professor a versão 3.15.2

## Como executar
bash
git clone https://github.com/alynnetoscano/Projeto-SmartPark-Sistema-de-Controle-de-Estacionamento-.git
cd smartpark-python
python main.py
  Executar arquivo SQL, escolha db_smartparkatualizado.sql e aperte F9. 
  Confira no conexao.py se usuário, senha e nome do banco são os do seu MySQL.

## Configurações
20 vagas · R$ 5,00/hora · 06h às 22h · permanência mínima de 1 hora.

## Objetivo

Controlar entradas e saídas de veículos, a ocupação das vagas e o faturamento de um estacionamento por meio de um programa de terminal.

## Funcionalidades

- Registrar entrada de veículo (bloqueia quando lotado) e salvar placa e modelo no banco
- Registrar saída com cálculo de cobrança e comprovante
- Ao sair, o veículo é removido da tabela veiculos e a passagem fica guardada em movimentacoes
- Consultar vagas disponíveis e os veículos estacionados agora
- Consultar faturamento, nº de saídas e valor médio
- Relatório de movimentações (lido do banco de dados)
- Tabela de preços (simulação de 1 a 5 horas)
- Encerramento com resumo final

## Requisitos

- Python **3.10 ou superior**.
- Nenhuma biblioteca externa é necessária.
- Antes de executar, importe o banco no HeidiSQL: Arquivo >

## Como executar

1. Clique em **Code > Download ZIP** no GitHub.
2. Extraia o arquivo ZIP.
3. Abra a pasta extraída no PyCharm.
4. Configure um interpretador Python 3.10 ou superior.
5. Abra `main.py` e escolha **Run 'main'**.

Ou, com o terminal aberto na pasta do projeto:
python main.py
Em alguns computadores Windows, também funciona `py main.py`.

## Organização dos arquivos

- `main.py` — menu principal e variáveis de controle do nosso projeto :).
- `movimentacao.py` — regras de entrada e saída.
- `financeiro.py` — cálculos e consultas de faturamento.
- `relatorios.py` — relatórios de vagas e movimentações.
- `config.py` — constantes e configurações.
- `README.md` — documentação do projeto.
- `.gitignore` — arquivos que não precisam ser publicados.

## Estrutura
 `main.py` - Menu principal e controle da execução (guarda contadores e faturamento) |
`movimentacao.py` - Regras de entrada e saída de veículos |
 `financeiro.py` -  Cálculos de cobrança e faturamento |
 `relatorios.py` - Exibição de relatórios |
`config.py` - Constantes do sistema |
`metodos.py` - Comandos SQL (inserir, remover e consultar veículos e movimentações)
 `conexao.py` -  Conexão com o MySQL |
 `db_smartparkatualizado.sql` - Banco de dados `db_smartpark` (tabelas `veiculos` e `movimentacoes`) |


