"""
Faça um programa que peça ao usuario para digitar um numero inteiro,
informe se este numero é par ou impar. Caso o usuarioa não digite um numero
inteiro, informe que não é um numero inteiro.
"""

while True:
    numero = input('digite um numero: ')
    try:
        numero_int = int(numero)
        if (numero_int % 2) == 0:
            print('seu numero é par')
        else:
            print('seu numero é impar')
        break
    except ValueError:
         print('não é um numero inteiro')

# primeira forma, do video:
"""
entrada = input('digite um numero: ')

if entrada.isdigit():
    entrada_int = int(entrada)
    par_impat = entrada_int % 2 == 0
    par_impar_texto = 'impar'

    if par_impar:
        par_impar_texto = ' '
    
    print(fo numeor {entrada_int} é {par_impar_texto}')
else:
    print('você não digitou um numero inteiro')
"""
 
#exercicio 2 :

"""
Faça um programa que pergunte a hora ao usuario e, baseando-se no horario
descrito, exiba a saudação apropriada. Ex.
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""
while True:
    hora = input('digite a hora: ')
    try:
        int_hora = int(hora)
        if int_hora <= 11:
            print('bom dia')
            break
        elif int_hora <= 17:
            print('boa tarde')
            break
        elif int_hora <= 18 or int_hora <= 23:
            print('boa noite')
            break
    except ValueError:
            print('digite um numero inteiro')


"""
Faça um programa que peça o primeiro nome do usuario. se o nome tiver 4 letras ou
menos escreva "seu nome é curto"; se tiver 5 e 6 letras, escreva
"seu nome é normal"; maior que 6 escreva "seu nome é muito grnade". 
"""
while True:
    nome = input('qual seu nome: ')
    tamanho = len(nome)
    try:
        if tamanho >= 1:
            if tamanho <= 4:
                print('seu nome é curto')
                break
            elif tamanho <= 6:
                print("seu nome é normal")
                break
            else:
                print("seu nome é muito grande")
                break
    except ValueError:
        print('formato invalido')
    

