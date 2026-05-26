while True:
    age = int(input("Digite sua idade: "))
    if 0 <= age <= 150:
        break
    print("Digite uma idade válida (0 a 150 anos)")
print(f"Sua idade: {age} anos")