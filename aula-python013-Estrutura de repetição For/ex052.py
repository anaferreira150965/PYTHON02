num = int(input("Digite um numero : "))
tot = 0
for c in range(1 , num + 1):
    if num % c == 0:
        print("\033[33m", end='')
        tot = tot + 1
    else:
        print("\033[31m", end='')
    print(f'{c}', end= ',' )
print(f'\n\033[mO numero {num} foi divisível {tot} vezes')
if tot == 2:
    print("E por isso é  primo")
else:
    print("E por isso ele Não é primo")

