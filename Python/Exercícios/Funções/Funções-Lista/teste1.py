#Receber um string e retornas uma lista com um string de vogais e outra de consoantes.
#ex: gera_lista('mano') --> ['ao','mn']

def letras(nome):

    cont = 0
    vogais = ['a','e','i','o','u','A','E','I','O','U']

    lisvogal = []
    lisconsoante = []

    while cont != len(nome):
        
        if nome[cont] in vogais:

            lisvogal.append(nome[cont])

        else:
            lisconsoante.append(nome[cont])


        cont = cont + 1

    return [''.join(lisvogal), ''.join(lisconsoante)]

            


print(letras(input('Digite um nome: ')))