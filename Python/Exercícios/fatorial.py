num = int(input('Escreva um número '))

multi = num

result = 1

while multi != 0:

    result = result * multi

    multi = multi - 1

    if multi == 0:
        print(f'{num}! é: {result}')

