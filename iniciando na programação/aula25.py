"""
interpolação basica de strings
s - string
d e i - int
f - float
x e  X - hexadecimal (ABCDEF0123456789)
"""

nome = 'Luiz'
preco = 1000.958978643
variavel = '%s, o preço é R$ %.2f' % (nome, preco) 
print(variavel)
print('O hexadecimal de %d é %04X' % (15, 15))
