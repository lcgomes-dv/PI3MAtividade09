while True:
    print("------Menu de Repetição------")
    print("1. Somar dois números")
    print("2. Subtrair dois números")
    print("3. Sair")
    op = int(input("Digite um número correspondente: "))
    print("")  
    if op == 1:
        num1 = int(input("Digite o 1° número: "))
        num2 = int(input("Digite o 2° número: "))
        print(f"A soma de {num1} + {num2} = {num1 + num2}")
        print("")
    elif op == 2:
        num1 = int(input("Digite o 1° número: "))
        num2 = int(input("Digite o 2° número: "))
        print(f"A subtração de {num1} - {num2} = {num1 - num2}")
        print("")
    elif op == 3:
        print("Saindo...")
        break
    else:
        print("Por favor, digite um número das opções acima")