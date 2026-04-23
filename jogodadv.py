print('--- SEJA BEM VINDO AO..DESVENDANDO A PALAVRA X ---')
print('Você possuí 10 tentativas. Aproveite!!')
palavra_sec = 'coração'
letras_certadas = ''
tentativas = 0
tentativas2 = 10
while tentativas2 > 0:
    tentativa = input('Digite uma letra:').capitalize().lower()
    tentativas += 1
    tentativas2 -= 1
    print('SUAS TENTATIVAS RESTANTES:',tentativas2 )
    if len(tentativa) > 1:
        print('por favor digite apenas uma letra por vez... TENTE NOVAMENTE!!')
        continue
    if tentativa in palavra_sec:
        letras_certadas += tentativa

    plvr_cmplt = ''

    for palavra in palavra_sec: 
        if palavra in letras_certadas:
            plvr_cmplt += palavra
        
        else:
            plvr_cmplt += '*'

    print('palavra formada:', plvr_cmplt)

    if plvr_cmplt == palavra_sec:
        print('PARABÉNS, VOCÊ DESVENDOU A PALAVRA x , A PALAVRA X É>>>', palavra_sec)
        print('tentativas: ', tentativas)
        letras_certadas = ''
        tentativas = 0
    

    


