n1 = int(input(f'Digite o 1º numero : '))
n2 = int(input(f'Digite o 2º numero : '))

opcao = 0

while opcao != 5:
    print('''Escolha uma opcao:
    [1] somar
    [2] multiplicar
    [3] maior
    [4] novos numeros
    [5] sair''')

    opcao = int(input(f'Digite uma opcao : '))
    if opcao == 1:
        soma = n1 + n2
        print(f"A soma é igual {n1} + {n2} = {soma}")
    elif opcao == 2:
        multiplicaçao = n1 * n2
        print(f"A multiplicação de {n1} x {n2} é igual a {multiplicaçao}")
    elif opcao == 3:
        if n1 > n2:
            maior = n1
        else:
            maior = n2
        print(f"Maior numero de {n1} e > {n2} e = {maior}")
    elif opcao == 4:
        print("Informe os numeros novos : ")
        n1 = int(input("Digite o primeiro numero: "))
        n2 = int(input("Digite o segundo numero: "))
    elif opcao == 5:
        print("Finalizando")
    else:
        print('Opcao invalida')
    print("=-=" * 10)
print("Fim do programa. Volte sempre")







