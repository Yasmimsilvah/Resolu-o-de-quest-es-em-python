import math

area = float(input("Digite o tamanho da área a ser pintada em metros quadrados: "))
area_com_folga = area * 1.1

litros_necessarios = area_com_folga / 6

# Situação 1: Apenas latas de 18 litros
latas_18L = math.ceil(litros_necessarios / 18)
preco_latas = latas_18L * 80
print(f"Comprando apenas latas de 18 litros:")
print(f"  Latas necessárias: {latas_18L}")
print(f"  Preço total: R$ {preco_latas:.2f}")

# Situação 2: Apenas galões de 3,6 litros
galoes_3_6L = math.ceil(litros_necessarios / 3.6)
preco_galoes = galoes_3_6L * 25
print(f"Comprando apenas galões de 3,6 litros:")
print(f"  Galões necessários: {galoes_3_6L}")
print(f"  Preço total: R$ {preco_galoes:.2f}")

# Situação 3: Misturando latas e galões
latas_mistas = int(litros_necessarios / 18)
litros_restantes = litros_necessarios % 18
galoes_mistos = math.ceil(litros_restantes / 3.6)

preco_misto = (latas_mistas * 80) + (galoes_mistos * 25)
print(f"Misturando latas e galões (menor desperdício):")
print(f"  Latas: {latas_mistas}")
print(f"  Galões: {galoes_mistos}")
print(f"  Preço total: R$ {preco_misto:.2f}")