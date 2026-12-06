num = int(input("Digite um numero : "))
tot = 0

for c in range(1 , num + 1):
    if num % c == 0:
        tot = tot + 1

if tot == 2:
    print("É primo")
else:
    print("Não é primo")

