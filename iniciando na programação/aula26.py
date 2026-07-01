"""
 Formatação básica de strings
 s - string
 d - int
 f - float
.<numero de digito>f
x ou X - hexadecimal
(caractere) (><^) (quantidade)
> - esquerda
< - direita
^ - centro
= - força o numero a aparecer depois dos zeros
sinal - + ou -
Ex,: 0>-100,.1f
conversion flags - !r !s !a __repr__ __str___  __asq__
"""
variavel = 'ABC'
print(f'{variavel}')
print(f'{variavel: >10}')
print(f'{variavel: <10}')
print(f'{variavel: ^10}')
print(f'{1000.45632456742423:,.2f}')
print(f'{1000.45632456742423:+,.2f}')
print(f'{-1000.45632456742423:,.2f}')
print(f'{1000.45632456742423:0>+10,.1f}')
print(f'{1000.45632456742423:0=+10,.1f}')
print(f'O hexadecimal de 1500 é {1500:08X}')

print(f'{variavel!r}')