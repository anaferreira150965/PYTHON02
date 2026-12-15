print("Gerador de PA")

primeiro = int(input("Primeiro termo: "))

razao = int(input("Razao PA : "))

termo = primeiro
contador = 1
total = 0
mais = 10

while mais != 0:
    total += mais
    while contador <= total:
        print(termo, end=", ")
        termo += razao
        contador += 1

    print("Pausa")
    mais = int(input("\nQuantos termos você quer mostrar a mais? "))
print(f'Progressão finalizada com {total} termos ')

print("FIM")
