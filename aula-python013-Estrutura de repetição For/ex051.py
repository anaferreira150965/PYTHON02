primeiro = int(input("Primeiro termo: "))

razao = int(input("Razao PA : "))

for c in range(1,11):
    print(primeiro, end=', ')
    primeiro = primeiro + razao

print("FIM")