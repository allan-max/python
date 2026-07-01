"""
Fatiamento de strings
 012345678
 Olá mundo
-987654321
Fatiamento [i:f:p] [::]
Obs.: a funão len retorna a qtd
de caracteres da str
"""

variavel = 'ola mundo'
print(variavel[4:8])
print(variavel[:5])

print(len(variavel)) # ele conta os caracteres

# print(variavel[0:len(variavel)])

print(variavel[0:9:1])
#   inicio : fim : pulos

print(variavel[::-1]) # ele começa a ir para tras