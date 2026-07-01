"""
Introdução ao try/except
try -> tentar executar o codigo
except -> ocorreu algum erro ao tentar executar
"""

numero_str = input('vou dobrar o numero que voce digitar: ')

# print(numero_str.isdigit()) # ve se o usuario digita apenas numeros, mas não lé o ponto

#if numero_str.isdigit():
#    numero_float = float(numero_str)
#    print(f'o dobro de {numero_str} é {numero_float * 2:.2f}')
#else:
#    print('isso não é um numero')

try:
    print('STR', numero_str)
    numero_float = float(numero_str)
    print('FLOAT', numero_float)
    print(f'o dobro de {numero_str} é {numero_float * 2:.2f}')
except:
    print('isso não é um numero')