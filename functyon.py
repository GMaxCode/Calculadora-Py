usuarios = []
nome = input('digite seu nome: ')
email = input('digite seu email: ')

def cadastrar_usuarios(nome,email):
    usuarios.append({'nome': nome, 'email': email})
    return usuarios 
resultado = cadastrar_usuarios(nome,email)
print(resultado)
