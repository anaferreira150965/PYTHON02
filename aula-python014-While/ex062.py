print("Gerador de PA")

primeiro = int(input("Primeiro termo: "))

razao = int(input("Razao PA : "))

termo = primeiro
contador = 0
novo = 0

while contador <= 10:
    print(termo, end=', ')
    termo = termo + razao
    contador = contador + 1
    if novo:
        novo = int(input("Digite um numero novo "))
        print(f"O numero novo é {novo}")


print("FIM")
