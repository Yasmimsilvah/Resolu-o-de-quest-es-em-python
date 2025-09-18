altura = float(input("Qual a sua altura? "))
sexo = input("Qual o seu sexo? (homem/mulher) ")

if sexo == "homem":
    peso_ideal = (72.7 * altura) - 58
else:
    peso_ideal = (62.1 * altura) - 44.7

print(f"O seu peso ideal é: {peso_ideal}kg")