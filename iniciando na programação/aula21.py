# Operadores logicos
# and (e) or (ou) not (não)

# and - todas as codições precisam ser verdadeiras.
# se qualquer valor for considerado falso,
# a expressão inteira será avaliada naquele valor
# são considerados falsy
# 0 0 .0 '' False
# tabem existe o tipo None que é
# usado para representar um não valor

entrada = input('[E]ntrar [S]air: ')
senha_digitada = input('Senha: ')

senha_permitida = '123456'

# if true:
#    ...
if entrada == 'E' and senha_digitada == senha_permitida:
    print('Entra')
else:
    print('Sair')

# Avaliação de curto circuito
print(True and False and True)
# Ele para aonde for falso, ele não olha mais nada depois

print(True and 0 and True)
# ele para no zero e retorna o zero