while True:
    num = int(input("Digite um número para ver sua tabuada: "))

    if num < 0:
        break

    cont = 1

    while cont <= 10:
        print(f"{num} x {cont} = {num * cont}")
        cont += 1

    print("-" * 30)

print("Programa encerrado!")