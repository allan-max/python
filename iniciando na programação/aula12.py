nome = input ("qual o seu nome ? \n")
altura = float(input ("qual a sua altura ? \n"))
peso = float(input ("qual o seu peso ? \n"))
imc = peso / (altura ** 2)

print("então esse são suas informações: ")
print(nome, "tem", altura, "pesa", peso, "quilos e seu IMC É")
print(imc)
