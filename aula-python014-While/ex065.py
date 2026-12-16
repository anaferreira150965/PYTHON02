quant = 0
media = 0
soma = 0
resp = "S"
maior = 0
menor = 0

while resp == 'S' :
    num = float(input("Digite um numero inteiro : "))
    soma = soma + num
    quant += 1
    if quant == 1:
        maior = num
    elif num > maior:
        maior = num
    if quant == 1:
        menor = num
    elif num < menor:
        menor = num


    resp = str(input("Quer continuar [S/N]: ")).upper()
if quant >= 0:
    media = soma / quant
else:
    print("Nenhum numero digitado")

print("Acabou")

print(f"O maior numero digitado é o {maior}")
print(f"O menor numero é o {menor} numero ")
print(f"A media é igual a {media:.2f}")
print(f"Foram digitados {quant} numeros e a soma é {soma}")

