print('Olá, Mundo!')
lista = list()
print('-' * 20 )
print('Calculadora v1.0'.center(20))
print('-' * 20 )
n1 = float(input('Digite o primeiro número: '))
lista.append(n1)
op = input('Digite a operação (+, -, *, /, 0): ')
n2 = float(input('Digite o segundo número: '))
if op == '+':
    resultado = n2 + lista[len(lista) - 1]
elif op == '-':
    resultado = n2 - lista[len(lista) - 1]
elif op == '*':
    resultado = n2 * lista[len(lista) - 1]
elif op == '/':
    if n2 != 0:
        resultado = n2 / lista[len(lista) - 1]
    else:
        resultado = 'Erro: Divisão por zero!'
elif op == '0':
    print('Saindo da calculadora...')
print(resultado)
while True:
    lista.clear()
    lista.append(resultado)
    op = input('Digite a operação (+, -, *, /, 0): ')
    n2 = float(input('Digite um número: '))
    if op == '+':
        resultado = lista[0] + n2
    elif op == '-':
        resultado = lista[0] - n2
    elif op == '*':
        resultado = lista[0] * n2
    elif op == '/':
        if n2 != 0:
            resultado = lista[0] / n2
        else:
            resultado = 'Erro: Divisão por zero!'
    elif op == '0':
        print('Saindo da calculadora...')
        break
    print(f'N1: \033[34m{lista[0]}\033[m')
    print(f'N2: \033[32m{n2}\033[m')
    print(f'Resultado: \033[31m{resultado}\033[m')
        