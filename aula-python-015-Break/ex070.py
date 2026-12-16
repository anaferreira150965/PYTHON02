
print("---- LOJA ----")

total = 0
cont = 0
mais1000 = 0
menor = 0
barato = ""

resp = "S"

while resp == "S":
    nome = str(input("Nome do produto: "))
    preco = float(input("Preço: R$ "))

    total = total + preco
    cont += 1

    if preco > 1000:
        mais1000 += 1

    if cont == 1 or preco < menor:
        menor = preco
        barato = nome

    resp = str(input("Quer continuar? [S/N]: ")).upper()

print("\n----- FIM DO PROGRAMA -----")
print(f"Total gasto na compra: R$ {total:.2f}")
print(f"Produtos acima de R$ 1000: {mais1000}")
print(f"O produto mais barato foi {barato}, custando R$ {menor:.2f}")
