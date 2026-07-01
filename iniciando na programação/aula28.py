nome = input('digite seu nome: ')
idade = input('digite sua idade: ')


if nome and idade:
    print(f'seu nome é {nome} ')
    print(f'seu nome invertido é {nome[::-1]} ')
    
    if ' ' in nome:
        print('seu nome tem espaço')
    else:
        print('seu nome não tem espaço')
    
    print(f'seu nome tem {len(nome)} caracteres')
    print(f'a primeira letra do seu nome é {nome[0]}')
    print(f'a ultima letra do seu nome é {nome[-1]}')
    int_idade = int(idade)
    ano = 2026 - int_idade 
    print(f'voce nasceu em {ano}')
else:
    print('Desculpe, voce deixou campos vazios')