numero1 = float(input('Digite o número: '))

numero2 = float(input('Digite o segundo número: '))

def calcular(a, b):
    operacao = input('Digite o operador: ')
    if operacao == '+':
     return a + b
    elif operacao == '-':
        return a - b
    elif operacao == '*':
        return a * b
    elif operacao == '/':
        return a / b
    else:
        print('Operador invalido')

print(calcular(numero1, numero2))







