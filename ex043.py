peso = float(input("Digite seu peso : "))
altura = float(input("Digite a sua altura : "))

imc = peso / (altura ** 2)

if imc < 18.5:
    print(f"Voce com imc de {imc:.2f} e está ABAIXO do peso")
elif imc >= 18.5 and imc <= 25:
    print(f"Voce com imc de {imc:.2f} e está com o peso IDEAL")
elif imc >= 25 and imc <= 30:
    print(f"Voce com imc de {imc:.2f} e está com SOBREPESO")
elif imc >= 30 and imc <= 40:
    print(f"Voce está com imc {imc:.2f} está OBESO")
else:
    print(f"Voce tem o imc de {imc:.2f} está com OBESIDADE MORBIDA")