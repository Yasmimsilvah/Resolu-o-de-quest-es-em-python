valor_hora = float(input("Digite o valor da sua hora de trabalho: "))
horas_trabalhadas = float(input("Digite a quantidade de horas trabalhadas no mês: "))
salario_bruto = valor_hora * horas_trabalhadas
if salario_bruto <= 900:
    ir = 0
    percentual_ir = 0
elif salario_bruto <= 1500:
    ir = salario_bruto * 0.05
    percentual_ir = 5
elif salario_bruto <= 2500:
    ir = salario_bruto * 0.1
    percentual_ir = 10
else:
    ir = salario_bruto * 0.2
    percentual_ir = 20
inss = salario_bruto * 0.1
fgts = salario_bruto * 0.11
total_descontos = ir + inss
salario_liquido = salario_bruto - total_descontos
print(f"\nSalário Bruto: R$ {salario_bruto:.2f}")
print(f"(-) IR ({percentual_ir}%) : R$ {ir:.2f}")
print(f"(-) INSS (10%) : R$ {inss:.2f}")
print(f"FGTS (11%) : R$ {fgts:.2f}")
print(f"Total de descontos : R$ {total_descontos:.2f}")
print(f"Salário Líquido : R$ {salario_liquido:.2f}")