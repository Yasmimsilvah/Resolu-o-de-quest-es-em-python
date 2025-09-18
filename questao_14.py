peso = float(input("Quantos quilos de peixe, João? "))
excesso = 0.0
multa = 0.0

if peso > 50:
    excesso = peso - 50
    multa = excesso * 4.00
print(f"Excesso: {excesso}kg")
print(f"Multa: R$ {multa}")