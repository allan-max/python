"""
link da documentação
Imutaveis que vimos: str, int, float, bool
"""

string = 'Luiz Otávio'
outra_variavel = f'{string[:3]}ABC{string[4:]}'
# string[3] = 'ABC'
print(outra_variavel)
print(string.upper())
print(string.__len__())