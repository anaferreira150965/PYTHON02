soma = 0
cont = 0

for c in range(1, 7):

    num = int(input(f"Digite um numero {c}º numero: "))

    if num % 2 == 0:
        soma += num
        cont += 1

print(f"Voce digitou {cont} numeros PARES e soma dos numeros pares é {soma}")
