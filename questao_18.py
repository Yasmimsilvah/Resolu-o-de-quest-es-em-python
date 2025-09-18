tamanho_mb = float(input("Digite o tamanho do arquivo em MB: "))
velocidade_mbps = float(input("Digite a velocidade da internet em Mbps: "))

tamanho_mbits = tamanho_mb * 8
tempo_segundos = tamanho_mbits / velocidade_mbps
tempo_minutos = tempo_segundos / 60

print(f"O tempo aproximado de download é de {tempo_minutos:.2f} minutos.")