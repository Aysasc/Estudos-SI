
FRETE = float(20.00)

DESGRATIS = float(100.00)
DES15 = float(500.00)
DES30 = float(1000.00)

desconto1 = 0.15
desconto2 = 0.30

parcelado = 0.10

compra = float(input("Digite o valor da compra"))
parcela = input("Vai parcelar? (Y para sim e N para não)")

if parcela == "y":

    if (compra >= DESGRATIS and compra < DES15):
        
        total = compra * (1 + parcelado)
        print(f'Frete Grátis! O valor é {total}')
        
    else:
    
        if (compra > DES15 and compra < DES30):
    
            total = compra * 0.10
            total = total * 0.15 
            total = total + FRETE
            
            
