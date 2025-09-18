lista_numeros = []
for i in range(5):  # Exemplo com 5 números
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    lista_numeros.append(numero)

numero_busca = int(input("Digite um número para pesquisar: "))
if numero_busca in lista_numeros:
    posicao = lista_numeros.index(numero_busca)
    print(f"O número {numero_busca} existe no vetor na posição {posicao}.")
else:
    print(f"O número {numero_busca} não existe no vetor.")