cidades = []
while len(cidades) < 6:
    nome_cidade = input(f"Digite o nome da {len(cidades) + 1}ª cidade: ")
    if nome_cidade in cidades:
        print("Esta cidade já foi inserida. Por favor, digite outro nome.")
    else:
        opcoes = input("Deseja adicionar algo ao nome da cidade? (S/N): ")
        if opcoes.upper() == 'S':
            complemento = input("Digite o que deseja adicionar: ")
            nome_cidade += " " + complemento
        cidades.append(nome_cidade)

maior_cidade = ""
for cidade in cidades:
    if len(cidade) > len(maior_cidade):
        maior_cidade = cidade

print("\nCidades cadastradas:")
for cidade in cidades:
    print(cidade)

print(f"\nA cidade com o nome mais extenso é: {maior_cidade}")