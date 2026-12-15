cont = 0
media = 0
soma = 0
resp = "S"

while resp == 'S' :
    num = float(input("Digite um numero inteiro : "))
    soma = soma + num
    cont += 1

    resp = str(input("Quer continuar [S/N]: ")).upper()
if cont > 0:
    media = soma / cont
else:
    print("Nenhum numero digitado")
print("Acabou")
print(f"A media é igual a {media}")
print(f"A soma é {soma}")

