def aprovacao (notap):
    if notap > 7:
        return 'Aprovado'
    elif notap < 7 and notap > 4:
        return 'Em exame'
    else:
        return 'Reprovado'
    
nota = int(input('Qual a sua nota?'))

print(aprovacao(nota))