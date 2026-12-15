
sexo = str(input('Digite o sexo da pessoa [M/F] : ')).strip().upper()[0]

while sexo not in 'MmFf':

    sexo = str(input('Sexo inválido, por favor digite um sexo valido: ').strip().upper()[0])

print(f'Sexo {sexo} registrado com sucesso')
