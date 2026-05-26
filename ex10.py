orcamento = int(input("Digite um orçamento máximo: "))
gasto_total = 0
while True: 
    gasto = int(input("Digite seu gasto: "))
    
    if gasto < 0:
        print("Gasto inválido, tente novamente.")
        break
    
    gasto_total += gasto
    
    if gasto_total >= orcamento:
        print("Orçamento estourado!")
        break
    else:
        print("Gasto registrado. Continue registrando seus gastos.")

print(f"Gasto total: {gasto_total}")
print(f"Orçamento restante: {orcamento - gasto_total}")