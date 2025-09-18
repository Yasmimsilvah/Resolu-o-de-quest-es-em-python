nums = []
for i in range(3):
    nums.append(float(input(f"Digite o {i+1}º número: ")))
nums.sort(reverse=True)
print("Números em ordem decrescente:", nums)