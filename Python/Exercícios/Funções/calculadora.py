def calculadora (numero1, numero2):

    operacao = input('Qual operação? (x para multiplicação, / para divisão, + para somar e - para diminuir)')

    if operacao == 'x':

        resultado = numero1*numero2
        print(f'O resultado é: {resultado}')
    
    elif operacao == '/':

        resultado = numero1/numero2
        print(f'O resultado é: {resultado}')
    
    elif operacao == '+':

        resultado = numero1+numero2
        print(f'O resultado é: {resultado}')
    
    elif operacao == '-':

        resultado = numero1-numero2
        print(f'O resultado é: {resultado}')

num1 = int(input('Insira o primeiro número'))
num2 = int(input('Insira o segundo número'))

calculadora(num1,num2)