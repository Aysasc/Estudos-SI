idade = int(input("Insira a sua idade"))

if idade < 16:
    print ("Não vota")
    
else:
    
    if idade >= 70 or idade < 18:
        print ("Optativo")
    
    else:
        print ("Obrigatório")

