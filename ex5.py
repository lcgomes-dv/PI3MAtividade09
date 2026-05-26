soma = 0

while True:
    n = int(input("Digite números quaisquer positivos (ou 0 para sair): "))
    if n == 0:
        print(f"Soma total: {soma}")
        print("Saindo...")
        break
    elif n > 0:
        soma += n
    else:
        print("Por favor, digite apenas números positivos.")
