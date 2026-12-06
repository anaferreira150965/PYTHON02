
from random import randint
from time import sleep

itens = ("PEDRA", "PAPEL", "TESOURA")

print("=-" * 11)
print("Suas opções:")
print("[ 0 ] PEDRA")
print("[ 1 ] PAPEL")
print("[ 2 ] TESOURA")

jogador = int(input("Qual é a sua jogada? "))

if jogador < 0 or jogador > 2:
    print("Jogada inválida!")
else:
    computador = randint(0, 2)

    print("JO")
    sleep(1)
    print("KEN")
    sleep(1)
    print("PO!!!")
    print("=-" * 11)

    print(f"Computador jogou {itens[computador]}")
    print(f"Jogador jogou {itens[jogador]}")
    print("=-" * 11)

    if computador == jogador:
        print("EMPATE!")
    elif computador == 0 and jogador == 1:
        print("JOGADOR VENCEU!")
    elif computador == 1 and jogador == 2:
        print("JOGADOR VENCEU!")
    elif computador == 2 and jogador == 0:
        print("JOGADOR VENCEU!")
    else:
        print("COMPUTADOR VENCEU!")

    print("=-" * 11)

