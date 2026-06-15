def raiz(a):

    if a < 0:
        raise ValueError('nao pode ser menor que 0')
    
    else:
        quad = a ** 0.5
        print(f'a raiz é: {quad}')
    return a
    
raiz(10)