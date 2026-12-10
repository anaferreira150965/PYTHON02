from datetime import date
atual = date.today().year
totmaior = 0
totmenor = 0

for pes in range(1, 8):

    nasc = int(input(f"Digite o ano de nascimento da {pes}º pessoa : "))
    idade = atual - nasc
    if idade >= 21:
        totmaior += 1
    else:
        totmenor += 1
print(f"Ao todo , {totmaior} pessoas atingiram a maioridade")
print(f"Ao todo , tivemos {totmenor} que não atingiram a maioridade")
