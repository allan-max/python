frase = 'O Python é uma linguagem de programação'\
    'multiparadigama.' \
    'Python foi criado por guido van Rossum.'

#   print(frase.count(' '))

i = 0
qtd_apareceu_mais_vezes = 0
letra_apareceu_mais_vezes = ' '

while i < len(frase):
    letra_atual = frase[i]
    
    if letra_atual == ' ':
        i += 1
        continue   

    qts_apareceu_atual = frase.count(letra_atual)

    if qtd_apareceu_mais_vezes < qts_apareceu_atual:
        qtd_apareceu_mais_vezes = qts_apareceu_atual
        letra_apareceu_mais_vezes = letra_atual


    i += 1

print(f'a letra que apreceu mais foi {letra_apareceu_mais_vezes} foi {qtd_apareceu_mais_vezes}')