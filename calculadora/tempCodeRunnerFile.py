continuar = 'N'

while continuar != 'N':
    numero1 = float(input('Digite o número: '))

    numero2 = float(input('Digite o segundo número: '))
    operacao = input('Digite o operador: ')

    if operacao == '+':
        numero1 + numero2
    elif operacao == '-':
        numero1 - numero2
    elif operacao == '*':
        numero1 * numero2
    elif operacao == '/':
        numero1 / numero2
    else:
        print('Operador invalido')
    
    continuar = input('Quer continuar? ')


print('Fim do programa')







