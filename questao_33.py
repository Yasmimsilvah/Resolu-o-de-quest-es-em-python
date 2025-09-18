alunos = []
for i in range(13):
    print(f"\nCadastrando aluno {i+1}:")
    nome = input("Nome: ")
    matricula = input("Matrícula: ")
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    media = (nota1 + nota2) / 2
    aluno = {'nome': nome, 'matricula': matricula, 'media': media}
    alunos.append(aluno)
print("\n--- Relatório de Alunos ---")
for aluno in alunos:
    print(f"Matrícula: {aluno['matricula']}, Nome: {aluno['nome']}, Média: {aluno['media']:.2f}")