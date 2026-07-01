nome = input ("qual o seu nome ? \n")
altura = float(input ("qual a sua altura ? \n"))
peso = float(input ("qual o seu peso ? \n"))
imc = peso / (altura ** 2)

linha_1 = f'{nome} tem {altura:.2f} pesa {peso} quilos e seu IMC É'
# Esse f é uma formatação da string, ele permite usar vareval dentro
# do texto sem ficar muito feio, pode formatar as casas demicimais tambem
# exemplo, {altura:.2f} duas casas depois do . ou {altura:,.2f} ele vai
# colocar uma virgula depois de 2 numeros

print("então esse são suas informações: ")
print(linha_1)
print(imc)
