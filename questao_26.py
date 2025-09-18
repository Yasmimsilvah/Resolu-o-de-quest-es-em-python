preco1 = float(input("Digite o preço do primeiro produto: "))
preco2 = float(input("Digite o preço do segundo produto: "))
preco3 = float(input("Digite o preço do terceiro produto: "))
precos = [preco1, preco2, preco3]
menor_preco = min(precos)
if menor_preco == preco1:
    print("Você deve comprar o primeiro produto.")
elif menor_preco == preco2:
    print("Você deve comprar o segundo produto.")
else:
    print("Você deve comprar o terceiro produto.")