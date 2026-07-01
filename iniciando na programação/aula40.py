"""calculadora com while"""

while True:
    numero1 = input('primeiro numero:  ')
    numero2 = input('segundo numero:  ')
    operador = input('operador (+-/*) :  ')

    num_1_float = 0
    num_2_float = 0
    numeros_validos = None
    try:
        num_1_float = float(numero1)
        num_2_float = float(numero2)
        numeros_validos = True
    except:
    # except Exception as error:
    #     print(error)    <- mostra o erro
        numeros_validos = None
    if numeros_validos is None:
        print('um ou ambos os numeros são invalidos')
        continue # se os numeoros forem none, e volta pro topo do laço
    
    operadores_permitidos = '+-/*'

    if operador not in operadores_permitidos:
        print('operador invalido')
        continue

    if len(operador) > 1:
        print('Digite apenas um oparador')
        continue
    
    print('calculando...')
    if operador == '+':
        print(num_1_float + num_2_float)
    elif operador == '-':
        print(num_1_float - num_2_float)
    elif operador == '/':
        print(num_1_float / num_2_float)
    elif operador == '*':
        print(num_1_float * num_2_float)
    else:
        print('com tu chegou aqui ?kkkk')


    sair = input('quer sair ? [s]sim ').lower().startswith('s')
    
    if sair is True:
        break