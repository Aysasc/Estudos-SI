def regis_presenca(nome, presenca):
    if nome in presenca:
        print(f'O aluno está presente')

    else:
        print(f'O aluno não esta presente')
        

nome1 = input("Digite um nome")

teste = ["Isaac", "Eu"]

regis_presenca(nome1, teste)

