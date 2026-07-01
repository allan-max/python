""" WHILE / ELSE """

string = 'Valor qualquer'


"""
i = 0
while i < len(string):
    letra = string[i]

    print(letra)
    i += 1
else:
    print('O else foi executado')

print('Fora do while')"""

i = 0
while i < len(string):
    letra = string[i]

    if letra == ' ':
        break

    print(letra)
    i += 1
else:
    print('não encontrei um espaço')

print('Fora do while, e achei o espaço')