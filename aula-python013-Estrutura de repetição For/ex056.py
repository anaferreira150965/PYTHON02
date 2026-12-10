soma_idade = 0
maior_idade_homen = 0
nome_homen_velho = ""
mulheres_menores = 0

for c in range(1, 5):

    nome = str(input("Digite o nome: "))
    idade = int(input("Digite sua idade: "))
    sexo = str(input("Digite o sexo [M/F]: ")).strip().upper()

    soma_idade += idade

    if sexo == "M":
        if idade > maior_idade_homen:
            maior_idade_homen = idade
            nome_homen_velho = nome

        if sexo == "F" and idade < 20:
            mulheres_menores += 1

media = soma_idade / 4

print(f"A idade média é  {media} anos")

if nome_homen_velho:
    print(f"O homen mais velho é {nome_homen_velho} com {idade}")
else:
    print("Não foi informado nenhum nome de homen")

print(f"Existem {mulheres_menores} mulheres com menos de 20 anos")


