palavra1 = input("Digite a primeira palavra: ")
palavra2 = input("Digite a segunda palavra: ")
palavra3 = input("Digite a terceira palavra: ")

maior_palavra = max(palavra1, palavra2, palavra3, key=len)
print(f"A maior palavra é '{maior_palavra}' com {len(maior_palavra)} caracteres.")