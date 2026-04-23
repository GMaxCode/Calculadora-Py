while True:
    num1 =  input ('Digite um número: ')
    num2 =  input ('Digite outro número: ')
    operador = input ('Digite um operador apenas->(+-/*) : ')

    numeros_validos = None
    n1_float = 0
    n2_float = 0

    try:
        n1_float = float(num1)
        n2_float = float(num2) 
        numeros_validos = True
    except:
        numeros_validos = None

    if numeros_validos is None:
        print('um ou ambos os números digitados são inválidos...')
        continue

    operadores_permitidos = '+-*/'

    if operador not in operadores_permitidos:
        print('operador inválido...')
        continue
    if len(operador) > 1:
        print('Digite apenas um operador...')

    if operador == '-':
        print(f'O valor de {n1_float} - {n2_float} é: {n1_float - n2_float}')
    elif operador == '+':
        print(f'O valor de {n1_float} + {n2_float} é: {n1_float + n2_float}')
    elif operador == '/':
        try:
            print(f'O valor de {n1_float} / {n2_float} é: {n1_float / n2_float}')
        except:
            print('não existe divisão por 0')
            continue
    elif operador == '*':
        print(f'O valor de {n1_float} * {n2_float} é: {n1_float * n2_float}')



    sair = input('deseja sair da calculadora ? responda com [sim] ou [não]: ')
    sair = sair.lower()
    sair = sair.startswith('s')
    if sair:
        break