horas_prod = int(input("Digite a quantidade de horas de produção: "))
hora_atual = 1
pecas_totais = 0

while hora_atual <= horas_prod:
    pecas_prod = int(input(f"Digite a quantidade de peças produzidas na {hora_atual}ª: "))
    pecas_totais += pecas_prod
    hora_atual += 1
    
    if horas_prod > 0:
        media_pecas = pecas_totais / horas_prod
    else:
        media_pecas = 0
print(f"Produção total: {pecas_totais} peças")
print(f"Produção média: {media_pecas:.2f} peças por hora")