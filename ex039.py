from datetime import date
nascimento = int(input("Qual o ano de nascimento? "))

atual = date.today().year
idade = atual - nascimento

print(f"Quem nasceu em {nascimento} tem {idade} anos em {atual}.")
if idade < 18:
    falta = 18 - idade
    print("Ainda não está na hora de se alistar.")
    print(f"Faltam {falta} anos para o alistamento.")
elif idade == 18:
    print("Está na hora de se alistar!")
else:
    passou = idade - 18
    print("Já passou do tempo de alistamento.")
    print(f"Você deveria ter se alistado há {passou} anos.")




