num1 = int(input('Insira o primeiro número'))
num2 = int(input('Insira o segundo número'))
sinal = input('Insira a operação: (-,x,/,+)')

if sinal == '-':
    print(num1 - num2)

elif sinal == '+':
    print(num1 + num2)

elif sinal == '/':
    print(num1 / num2)

elif sinal == 'x':
    print(num1 * num2)

else:
    print("Operação inválida")

