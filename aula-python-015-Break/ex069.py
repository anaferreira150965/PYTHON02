cont18 = 0
homens = 0
mulheres20 = 0
resp = 'S'

while resp == 'S':
    idade = int(input("Idade: "))
    sexo = str(input("Sexo [M/F]: ")).upper()

    if idade > 18:
        cont18 += 1

    if sexo == 'M':
        homens += 1

    if sexo == 'F' and idade < 20:
        mulheres20 += 1

    resp = str(input("Quer continuar? [S/N]: ")).upper()

print("-" * 30)
print(f"Pessoas com mais de 18 anos: {cont18}")
print(f"Homens cadastrados: {homens}")
print(f"Mulheres com menos de 20 anos: {mulheres20}")
print("FIM")