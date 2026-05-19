import random
import os
from auxiliar.operacoes import dobro, triplo, quadrado, metade

# # Função Dobro.
# def dobro(num): 
#     d2 = num * 2
#     return d2


# # Função Triplo.
# def triplo(num):
#     d3 = num * 3    
#     return d3


# # Função Quadrado. 
# def quadrado(num):
#     d4 = num ** 2    
#     return d4


# # Função Metade.
# def metade(num):
#     dm = num / 2
#     return dm


# Início
os.system('cls') # limpeza de terminal

# Entrada de valor pelo usuário.
# num = int(input('Digite um número: '))

# Entrada de valor pelo usuário.
num = random.randint(5, 25)
print(f'Número selecionado: {num}')

print('\n ##### MENU DE OPÇÕES #####')
print(30 * '=')

print('[1] - Dobro\n[2] - Triplo\n[3] - Quadrado\n[4] - Metade')
opcao = int(input('\nInforme a sua opção: '))

match opcao:
    case 1:
        resultado = dobro(num)
    case 2:
        resultado = triplo(num)
    case 3:
        resultado = quadrado(num)
    case 4:
        resultado = metade(num)
    case _:
        resultado = 'Opção inválida'
              
print(f'\nResultado: {resultado}')
