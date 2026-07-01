# operadores in e not in
# strings são iteraveis
# 0 1 2 3 4 5
# O t á v i o
# -6-5-4-3-2-1

nome = 'Otávio'
print('----in----')
# print(nome[2])
# print(nome[-4])
print('á' in nome)
print('z' in nome)
print('vio' in nome)
print('----not in-----')
print('vio'  not in nome)

nome1 = input('Digite seu nome:')
encontrar = input('Digite o que deseja encontrar: ')

if encontrar in nome1:
    print(f'{encontrar} está em {nome1}')
else:
    print(f'{encontrar} não está em {nome1}')