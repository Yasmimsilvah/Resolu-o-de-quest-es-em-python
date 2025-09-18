gabarito = ('A', 'C', 'B', 'D', 'E', 'A', 'B', 'C', 'D', 'E', 'A', 'A', 'B', 'B', 'C', 'C', 'D', 'D', 'E', 'E')
continuar = 'S'
total_questoes = len(gabarito)
nota_corte = total_questoes * 0.6

while continuar.upper() == 'S':
    respostas_aluno = []
    print("\nPreencha as respostas do aluno (A, B, C, D, E):")
    for i in range(total_questoes):
        resposta = input(f"Questão {i+1}: ").upper()
        respostas_aluno.append(resposta)

    acertos = 0
    for i in range(total_questoes):
        if respostas_aluno[i] == gabarito[i]:
            acertos += 1
    
    print(f"Quantidade de acertos: {acertos}")
    if acertos >= nota_corte:
        print("Classificado")
    else:
        print("Desclassificado")

    continuar = input("Deseja cadastrar outro aluno? (S/N): ")