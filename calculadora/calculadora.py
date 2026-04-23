continuar = 'S'

while continuar != 'N':
    numero1 = float(input('Digite o número: '))

    numero2 = float(input('Digite o segundo número: '))
    operacao = input('Digite o operador: (+, -, *, /) ')

    if operacao == '+':
        print(numero1 + numero2)
    elif operacao == '-':
        print(numero1 - numero2)
    elif operacao == '*':
        print(numero1 * numero2)
    elif operacao == '/':
        print(numero1 / numero2)
    else:
        print('Operador invalido')
    
    continuar = input('Quer continuar? ').upper().strip()


print('Fim do programa')







