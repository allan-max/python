"""
repetições
while (enquanto)
Executa uma ação enquanto uma condição for verdadeira
loop infinito -> quando um codigo não tem fim
"""

condicao = True

while condicao:
    nome = input('qual o seu nome: ')
    print(f'seu nome é {nome}')

    if nome ==  'sair':
        break
    
print('acabou')