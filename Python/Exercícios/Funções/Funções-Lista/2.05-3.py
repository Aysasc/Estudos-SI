#Receber uma string e retornar uma lista de letras que se repetem
#ex: maaaano --> ['a'] 

def repeat(nome):
    
    cont = 0
    vistas = []
    repetidas = []

    while cont != len(nome):

        if nome[cont] in vistas:

            repetidas.append(nome[cont])

        else:
            vistas.append(nome[cont])
        

        cont = cont + 1

    return repetidas

print(repeat(input('Digita ai: ')))



