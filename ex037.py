num = int(input("Digite um numero : "))

print("Escolha a base de conversão:")
print("1 - Binário")
print("2 - Octal")
print("3 - Hexadecimal")

opcao = int(input("Sua opção: "))

if opcao == 1:
    print(f"Binário: {bin(num)[2:]}")
elif opcao == 2:
    print(f"Octal: {oct(num)[2:]}")
elif opcao == 3:
    print(f"Hexadecimal: {hex(num)[2:]}")
else:
    print("Opção inválida!")
