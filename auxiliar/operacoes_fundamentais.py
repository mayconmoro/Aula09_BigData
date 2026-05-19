# FUNÇÃO SOMAR:
def soma(num1, num2):
    return num1 + num2
    #return adicao # ou return num1 + num2 ignorando a necessidade da variavel acima (adicao)


# FUNÇÃO SUBTRAIR:
def subtracao(num1, num2):
    return num1 - num2
    

# FUNÇÃO MULTIPLICAR:
def multiplicacao(num1, num2):
    return num1 * num2
    

# FUNÇÃO DIVISÃO:
def divisao(num1, num2):
    if num2 == 0:
        return 'Operação inválida' # denominador não pode ser zero, ocorrerá erro na operaçao
    return num1 / num2
    