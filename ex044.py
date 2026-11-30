produto = float(input("Digite o valor do produto: R$ "))

print("Escolha a forma de pagamento :")
print("1 - A vista")
print("2 - 1 vez no cartão")
print("3 - 2 vezes no cartão")
print("4 - 3 vezes no cartão")

opcao = int(input("Sua opção: "))

if opcao == 1:
    print(f"Pagamento a vista tem 10% de desconto R$ {produto*0.90:.2f}")
elif opcao == 2:
    print(f"Pagamento no cartão 5% de desconto R$ {produto*0.95:.2f}")
elif opcao == 3:
    print(f"Duas vezes no cartão preço normal R$ {produto:.2f} ")
elif opcao == 4:
    print(f"Tres vezes no cartão juros de 20% R$ {produto*1.20:.2f} ")
else:
    print("Opçao inválida ...")
