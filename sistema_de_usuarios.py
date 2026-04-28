import json 

print('---- seja bem vindo ao User Sistem ----')
usuarios = []

while True:


    print('1- se quiser se cadastrar no sistema. ')
    print('2- se quiser uma lista de usuarios cadastrados. ')
    print('3- se quiser sair do User Sistem')
    oqdsj = input('qual opção deseja: ')

    if oqdsj == '1':
        nome = str(input('digite seu nome: '))
        email = str(input('digite seu email: '))

        usuario = {'nome': nome, 'email': email }
        usuarios.append(usuario)
        print(f'usuario: {nome} | do email: {email} | cadastrado com sucesso!!!')
        with open('usuario.json', 'w' ) as arquivo:
            json.dump(usuarios,arquivo, indent=4)
         
        mais_1m = input('deseja cadastrar mais um usuario ? responda [sim] ou [não]: ').lower().strip()
    if mais_1m == "sim":
            continue
    elif mais_1m == "não":
            print('muito obrigado, até mais...')
            break

    elif oqdsj == '2':
        if not usuarios:
            print('ainda não tem usuario cadastrado no sistem. ')
        else:
            for i, u in enumerate(usuarios, 1):
                print(f"{i}. Nome: {u['nome']} | Email: {u['email']}")
    elif oqdsj == '3':
        print('muito obrigado, até mais...')
        break
    else:
        print('por favor digite apenas numeros. ')
        continue
