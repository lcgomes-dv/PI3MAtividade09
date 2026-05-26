num_ini = int(input("Digite um número inicial: "))
num_fin = int(input("Digite um número final: "))

while num_ini <= num_fin:
    if num_ini % 2 == 0:
        print(num_ini)
    num_ini += 1