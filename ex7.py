n = int(input("Digite um número para o lançamento: "))
cont = 0

while n >= cont:
    print(n, end = " ")
    n -= 1
    if n == cont:
        print("--> Lançamento")
        break