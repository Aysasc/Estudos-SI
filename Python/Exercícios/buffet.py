#Crie um programa que registre a pesagem que deu no prato da pessoa e quantas latas de refri ela tomou. Escrever o gasto final.

#preço do kg: 103,00
#acima de 69,00 é livre
#lata de refri: 8,00

PRECOREFRI = float(8.00)
PRECOKG = float(103.00)

kg = float(input("Digite os quilos"))
kgtotal = PRECOKG * kg
refri = int(input("Quantos refris?"))
refriqtd = PRECOREFRI * refri


if (kgtotal < 69):
    preco = float(kgtotal + refriqtd)
    print(f'Não é livre. O preço é {preco} e você tomou {refri}')
    
else:
    preco = 69 + refriqtd
    print(f'Buffet livre. O preço é {preco} e você tomou {refri}')


