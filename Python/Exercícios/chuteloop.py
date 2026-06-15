import random as rd #traz um código que está em outro arquivo

rd.seed() #usa dados do meio ambiente para fazer o aleatório

'''
while True:
    sec = rd.randint(0,100)
    print(sec)
'''    

limite = 20
sec = rd.randint(0,20)
chute = -1

tentativa = 5
cont = 0

while chute != sec and cont < 5:

    chute = int(input(f'Chuta um nº entre 0 e {limite}: '))
    cont = cont + 1
    
    if chute == sec:
       print("Parabéns")
        
    else:  
        print("ERROU!!!!")
        print(f'Já foram {cont} tentativas')
            
    
            
        
print("FIM")


