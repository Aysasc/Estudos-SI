num = int(input("Digite um número: "))

cont = 0

while cont != num:

    cont = cont + 1

    resto = num % cont

    if resto == 0:
        print(cont)