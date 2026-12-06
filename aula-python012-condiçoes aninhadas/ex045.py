from random import randint

print("=-" * 20)
print("Vamos jogar JOKENPÔ!")
print("=-" * 20)

print("Escolha:")
print("[ 0 ] PEDRA")
print("[ 1 ] PAPEL")
print("[ 2 ] TESOURA")

jogador = int(input("Qual é a sua escolha? "))

computador = randint(0, 2)

print("-" * 30)

if jogador < 0 or jogador > 2:
    print("Opção inválida!")
else:
    print(f"Computador escolheu: {computador}")
    print(f"Você escolheu: {jogador}")

    if jogador == computador:
        print("EMPATE!")
    elif (jogador == 0 and computador == 2) or \
         (jogador == 1 and computador == 0) or \
         (jogador == 2 and computador == 1):
        print("VOCÊ VENCEU!")
    else:
        print("COMPUTADOR VENCEU!")
