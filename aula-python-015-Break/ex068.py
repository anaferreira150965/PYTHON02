from random import randint

print("=-" * 20)
print("VAMOS JOGAR PAR OU ÍMPAR")
print("=-" * 20)

vitorias = 0

while True:
    jogador = int(input("Digite um valor: "))
    computador = randint(0, 10)

    total = jogador + computador

    escolha = str(input("Par ou Ímpar? [P/I]: ")).upper()

    print(f"Você jogou {jogador} e o computador {computador}. Total de {total}")

    if total % 2 == 0:
        resultado = "P"
        print("DEU PAR!")
    else:
        resultado = "I"
        print("DEU ÍMPAR!")

    if escolha == resultado:
        vitorias += 1
        print("Você VENCEU!")
        print("Vamos jogar novamente...")
    else:
        print("Você PERDEU!")
        break

print(f"GAME OVER! Você venceu {vitorias} vezes consecutivas.")