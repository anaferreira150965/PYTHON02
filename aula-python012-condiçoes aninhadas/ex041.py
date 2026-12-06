from datetime import date

nascimento = int(input("Digite o ano de nascimento : "))

atual = date.today().year

ano = atual - nascimento
if ano <= 9:
    print(f"Voce tem {ano} e sua categoria é MIRIM ")
elif ano > 9 and ano <= 14:
    print(f"Voce tem {ano} e sua categoria é INFANTIL")
elif ano > 14 and ano <= 19:
    print(f"Voce tem {ano} e sua categoria é JUNIOR")
elif ano > 19 and ano <= 25:
    print(f"Voce tem {ano} e sua categoria é SENIOR")
else:
    print(f"Voce tem {ano} e sua categoria é MASTER")




