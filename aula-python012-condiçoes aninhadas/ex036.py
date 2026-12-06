casa = float(input("Qual o valor da casa R$  "))
salario = float(input("Qual o valor do seu salário R$ "))
anos = int(input("Em quantos anos vc vai pagar a casa : "))
prestacao = casa / (anos * 12)

if prestacao <= salario * 0.30:
    print("\033[32mEmpréstimo APROVADO!\033[m")
    print(f"Prestação mensal: R$ {prestacao:.2f}")
else:
    print("\033[31mEmpréstimo NEGADO!\033[m")
    print(f"Prestação mensal: R$ {prestacao:.2f}")

