n = 0
s = 0
c = 0
while True:
    n = int(input("Digite um numero [999 para parar]: "))
    if n == 999:
        break
    c += 1
    s += n

print(f"Foram digitados {c} numeros e a soma foi {s}")
