# Criar uma função para cada operação aritmética
# Algoritmo deverá pedir 02 números
# Oferecer opções

import random
import os
from aula09.auxiliar.operacoes_fundamentais import soma, subtracao, multiplicacao, divisao

# # FUNÇÃO SOMAR:
# def soma(num1, num2):
#     adicao = num1 + num2
#     return adicao # ou return num1 + num2 ignorando a necessidade da variavel acima (adicao)


# # FUNÇÃO SUBTRAIR:
# def subtracao(num1, num2):
#     diminuir = num1 - num2
#     return diminuir


# # FUNÇÃO MULTIPLICAR:
# def multiplicacao(num1, num2):
#     multi = num1 * num2
#     return multi


# # FUNÇÃO DIVISÃO:
# def divisao(num1, num2):
#     if num2 == 0:
#         return 'Operação inválida' # denominador não pode ser zero, ocorrerá erro na operaçao
#     dividir = num1 / num2
#     return dividir


# Início
os.system('cls') # limpeza de terminal

# Entrada de valor pelo usuário.
# num1 = float(input('Digite o primeiro número: '))
# num2 = float(input('Digite o segundo número: '))

# Entrada de valor pelo usuário.
num1 = random.randint(1, 20)
num2 = random.randint(1, 10)
print(f'Primeiro número {num1}\nSegundo número: {num2}')

print('\n ##### MENU DE OPÇÕES #####')
print(30 * '=')

print('[1] - Somar\n[2] - Subtrair\n[3] - Multiplicar\n[4] - Dividir')
opcao = int(input('\nInforme a sua opção: '))

# Processamento.
match opcao:
    case 1:
        print(f'\nOpção Soma selecionada!')
        calculo = soma(num1, num2)
    case 2:
        print(f'\nOpção Subtração selecionada!')
        calculo = subtracao(num1, num2)
    case 3:
        print(f'\nOpção Multiplicação selecionada!')
        calculo = multiplicacao(num1, num2)
    case 4:
        print(f'\nOpção Divisão selecionada!')
        calculo = divisao(num1, num2)
    case _:
        calculo = 'Opção inválida'

# Saída.           
print(f'Resultado: {calculo}')
