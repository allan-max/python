"""
Iterando strings com while
"""

nome = 'Luiz Otavio'
# tamanho_nome = len(nome)


i = 0
novo_nome = ' '

while i < len(nome):
    letra = nome[i]
    novo_nome += f'*{letra}'
    #print(letra)
    i += 1

novo_nome += '*'
print(novo_nome)
