
n = int(input("Digite um numero : "))
contador = n
fatorial = 1
print(f"Calculando {n}! = ", end="")

while contador > 0:
    print(contador, end='')
    print(" x " if contador > 1 else " = ", end='')
    fatorial = fatorial * contador
    contador = contador - 1

print(f" {fatorial}")