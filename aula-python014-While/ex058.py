from random import randint
computador = randint(0,10)
print('Sou seu computador ...Acabei de pensar em um numero de 0 a 10 ... ')
print('Consegue advinhar')
acertou = False
palpites = 0
while not acertou:
    jogador = int(input("Qual o seu palpite... "))
    palpites = palpites + 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... tente mais uma vez')
        elif jogador > computador:
            print('Menos... tente mais uma vez')
print(f'Acertou com {palpites} palpites ')

