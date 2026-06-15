#Função que receba um string e retornar uma lista sendo que cada caractere é um elemento da lista
#ex: gera_lista('mano') --> ['m','a','n','o',]

def lista(nome):

    lis = []
    cont = 0

    while cont != len(nome):

        lis.append(nome[cont])

        cont = cont + 1

        if cont == len(nome):
            
            return lis



print(lista(input('Digite o nome para adicionar na lista: ')))