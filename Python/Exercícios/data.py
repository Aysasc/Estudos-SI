dia = int(input("Digite o dia"))
mes = int(input("Digite o mês"))
ano = int(input("Digite o ano"))

if (mes < 1 or mes > 12 or dia <1 or dia > 31):
    print("Data inválida")
    
else:
    if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
        print("Data inválida")
    
    else:
        if dia > 30:
            print("Data Inválida")
            
        else:
            if dia > 28 and mes == 2:
                if ano % 4 == 0 or (ano % 100 != 0 or ano % 400 == 0):
                    print("Data inválida")
                    
            else:
                print("Data válida")
    
