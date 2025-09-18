pessoas = {}
while True:
    print("\n--- Cadastro de Pessoas ---")
    nome = input("Nome: ")
    altura = float(input("Altura (em metros): "))
    peso = float(input("Peso (em kg): "))
    cpf = input("CPF: ")
    sexo = input("Sexo: ")
    pessoas[cpf] = {'nome': nome, 'altura': altura, 'peso': peso, 'sexo': sexo}
    continuar = input("Deseja cadastrar mais pessoas? (S/N): ").upper()
    if continuar == 'N':
        break
while True:
    cpf_busca = input("\nDigite o CPF da pessoa para calcular o IMC (ou 'sair' para finalizar): ")
    if cpf_busca.lower() == 'sair':
        break
    if cpf_busca in pessoas:
        pessoa = pessoas[cpf_busca]
        altura = pessoa['altura']
        peso = pessoa['peso']
        imc = peso / (altura ** 2)
        print(f"Nome: {pessoa['nome']}")
        print(f"IMC: {imc:.2f}")
    else:
        print("CPF não encontrado.")