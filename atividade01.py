# Criar uma função para cada operação aritmética
# Algoritmo deverá pedir 02 números
# Oferecer opções

# FUNÇÃO SOMAR:
def soma(num1, num2):
    adicao = num1 + num2
    return adicao


# FUNÇÃO SUBTRAIR:
def subtracao(num1, num2):
    diminuir = num1 - num2
    return diminuir


# FUNÇÃO MULTIPLICAR:
def multiplicacao(num1, num2):
    multi = num1 * num2
    return multi


# FUNÇÃO DIVISÃO:
def divisao(num1, num2):
    dividir = num1 / num2
    return dividir


# Entrada de valor pelo usuário.
num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))

print('\n ##### MENU DE OPÇÕES #####')
print(30 * '=')

print('[1] - Somar\n[2] - Subtrair\n[3] - Multiplicar\n[4] - Dividir')
opcao = int(input('\nInforme a sua opção: '))

match opcao:
    case 1:
        calculo = soma(num1, num2)
    case 2:
        calculo = subtracao(num1, num2)
    case 3:
        calculo = multiplicacao(num1, num2)
    case 4:
        calculo = divisao(num1, num2)
    case _:
        calculo = 'Opção inválida'
              
print(f'\nResultado: {calculo}')
