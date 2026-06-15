#Não terminado, corrija depois

nome = input("Escreva seu nome")
hora = int(input("Insira a hora"))
minuto = int(input("Insira o minuto"))

if (hora >= 6 and (minuto >= 0 and minuto <60)) and (hora <= 12 and minuto == 0):
    
    print(f'Bom dia {nome}, é {hora}:{minuto}')
    
else:
    
    if (hora >= 12 and (minuto >= 1 and minuto <60)) and (hora <= 18 and (minuto >= 0 and minuto <60)):
    
        print(f'boa tarde {nome}, é {hora}:{minuto}')
    
    else:
        
        if ((hora >= 18 and hora <=24) or ( hora >= 0 and hora <=5 )) and (minuto >= 1 and minuto <60):
        
         print(f'boa noite {nome}, é {hora}:{minuto}')

