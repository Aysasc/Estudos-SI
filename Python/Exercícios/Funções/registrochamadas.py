def registrar_presenca(nome, presente):
    if presente:
        print(f'✓ {nome} presente')
    else:
        print(f'✗ {nome} faltou')


def calcular_frequencia(faltas, aulas):
    frequencia = ((aulas - faltas) / aulas) * 100
    return frequencia


def verificar_situacao(frequencia):
    if frequencia >= 75:
        return 'Aprovado'

    elif frequencia >= 60:
        return 'Recuperação'

    else:
        return 'Reprovado'


faltas_hoje = 0

nome = input('Digite o nome do aluno: ')

presente = ''

while presente not in ('s', 'n'):

    presente = input('O aluno está presente? (s/n): ').lower()

    if presente == 's':
        registrar_presenca(nome, True)

    elif presente == 'n':
        registrar_presenca(nome, False)
        faltas_hoje += 1

    else:
        print('Insira uma informação válida.')


aulas = int(input('Quantas aulas a disciplina tem? '))
faltas = int(input('Quantas faltas o aluno já possui (sem contar hoje)? '))

faltas_totais = faltas + faltas_hoje

frequencia = calcular_frequencia(faltas_totais, aulas)

print(f'\nFrequência: {frequencia:.2f}%')
print(f'Situação: {verificar_situacao(frequencia)}')