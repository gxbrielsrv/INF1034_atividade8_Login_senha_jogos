from pygame import *

import random

#testa se as ultimas 8 letras do email sao iguais a '@puc.com', retornando True,
#caso nao seja, retorna False
def valida_email(email):
    return email[-8:] == '@puc.com'

#testa cada letra na palavra, verificando se alguma delas é maiuscula
#retornando True, apos verificar todas as letras, caso nenhuma seja maiuscula,
#retorna False 
def possuiMaiuscula(palavra):
    for letra in palavra:
        if 'A' <= letra <= 'Z': # letra.isupper()
            return True
    return False


#testa cada letra na palavra, verificando se alguma delas é minuscula
#retornando True, apos verificar todas as letras, caso nenhuma seja minuscula,
#retorna False 
def possuiMinuscula(palavra):
    for letra in palavra: 
        if 'a' <= letra <= 'z': # letra.islower()
            return True
    return False

#testa cada caracter na palavra, verificando se algum deles é um numero,
#retornando True, apos verificar todos os caracteres, caso nao possua nenhum numero,
#retorna False 
def possuiNumero(palavra):
    for caracter in palavra:
        if '0' <= caracter <= '9':
            return True
    return False



#Testa se todas as funcoes criadas anteriormente retornam True, retornando True também,
#caso alguma das funçoes nao retorne True, retorna False
def valida_senha(senha):
    check_tamanho = len(senha) >= 8
    check_maiuscula = possuiMaiuscula(senha)
    check_minuscula = possuiMinuscula(senha)
    check_numero = possuiNumero(senha)
    return check_tamanho and check_maiuscula and check_minuscula and check_numero 

#print(valida_senha('Miggom123!@#'))


def criptografa_senha(senha):
    senha_cripto = ""
    for char in senha:
        if char.isdigit():
            ref = ord('0') 
            ascii_char = ord(char)             #1 - TRANFORMAR O CARACTER EM SEU NUMERO DECIMAL
            pos_alpha = ascii_char - ref       #2 - SUBTRAIR A REFERENCIA
            pos_cesar = pos_alpha + 3          #3 - SOMAR 3 AO RESULTADO
            pos_resto = pos_cesar % 10         #4 - FAZER O RESTO DO RESULTADO DA SOMA COM A QUANTIDADE DE CARACTERES DA 'SEÇAO'(10)
            letra_cesar = chr(pos_resto + ref) #5 - SOMAR O RESTO A REFERENCIA
                                               #6 - CONVERTER O VALOR DECIMAL PARA CARACTER
            senha_cripto += letra_cesar
        elif 'A' <= char <= 'Z':
            ref = ord('A') 
            ascii_char = ord(char)             #1 - TRANFORMAR O CARACTER EM SEU NUMERO DECIMAL
            pos_alpha = ascii_char - ref       #2 - SUBTRAIR REFERENCIA
            pos_cesar = pos_alpha + 3          #3 - SOMAR 3 AO RESULTADO
            pos_resto = pos_cesar % 26         #4 - FAZER O RESTO DO RESULTADO DA SOMA COM A QUANTIDADE DE CARACTERES DA 'SEÇAO'(26)
            letra_cesar = chr(pos_resto + ref) #5 - SOMAR O RESTO A REFERENCIA
                                               #6 - CONVERTER O VALOR DECIMAL PARA CARACTER
            senha_cripto += letra_cesar
        elif 'a' <= char <= 'z':
            ref = ord('a') 
            ascii_char = ord(char)             #1 - TRANFORMAR O CARACTER EM SEU NUMERO DECIMAL
            pos_alpha = ascii_char - ref       #2 - SUBTRAIR REFERENCIA
            pos_cesar = pos_alpha + 3          #3 - SOMAR 3 AO RESULTADO
            pos_resto = pos_cesar % 26         #4 - FAZER O RESTO DO RESULTADO DA SOMA COM A QUANTIDADE DE CARACTERES DA 'SEÇAO'(26)
            letra_cesar = chr(pos_resto + ref) #5 - SOMAR O RESTO A REFERENCIA
                                               #6 - CONVERTER O VALOR DECIMAL PARA CARACTER
            senha_cripto += letra_cesar
        else:
            senha_cripto+= char
    return senha_cripto
    
#print(criptografa_senha('Gabsar123'))







def casinha_pygame():
    init()

    #background_color = '#97d1fa'

    #sfx
    manha_sfx = mixer.Sound('manha.wav')
    tarde_sfx = mixer.Sound('tarde.wav')
    noite_sfx = mixer.Sound('noite.wav')
    manha_sfx.set_volume(0.2)
    tarde_sfx.set_volume(0.2)
    noite_sfx.set_volume(0.2)

    #margem da tela = 
    margem_left = 40
    margem_right = 1040 
    margem_top = 50
    margem_bottom = 670

    #sol variaveis
    sol_x = 200
    sol_y = 150
    cor_manha = (151, 209, 250)
    cor_tarde = (207, 114, 0)
    cor_noite = (1, 17, 64)

    #funcao ceu:
    def corCeu(cor1, cor2, tempo):
        r = (cor1[0] + (cor2[0] - cor1[0]) * tempo)
        g = (cor1[1] + (cor2[1] - cor1[1]) * tempo)
        b = (cor1[2] + (cor2[2] - cor1[2]) * tempo)

        return (r, g, b)
    background_color = cor_manha


    #imagens
    newton_img = image.load("newton.png")
    newton_img = transform.scale(newton_img,(250,250))
    maca_img = image.load("maca.png")
    maca_img = transform.scale(maca_img,(50,50))

    #texto
    newton_font = font.Font("contrast.ttf", 30)
    newton_text = newton_font.render("I am Newton", True, (0,0,0))

    #musica
    # mixer_music.load("newton_music.mp3")
    # mixer_music.play(-1)
    # music = mixer.Sound("newton_music.mp3")
    # music.set_volume(0.1)


    window = display.set_mode((1280,720))
    window.fill((151, 209, 250))
    running = True
    clock = time.Clock()



    movimentosol = False




    #nuvem andando
    nuvem_x = 800
    velocidade = 4
    sol_x = 160
    sol_y = 50








    timer = 0

    while running:
        clock.tick(60)
        for ev in event.get():
            if ev.type == QUIT:
                running = False
            if ev.type == KEYDOWN:
                if ev.key == K_m:
                    movimentosol = not movimentosol
            if movimentosol:
                if ev.type == MOUSEMOTION:
                    sol_x, sol_y = ev.pos
                if ev.type == MOUSEBUTTONUP:
                    if ev.button == 1:
                        manha_sfx.stop()
                        tarde_sfx.stop()
                        noite_sfx.stop()
                    if sol_x < 400:
                        manha_sfx.play()
                    elif sol_x > 800:
                        noite_sfx.play()
                    else:
                        tarde_sfx.play()

        dt = clock.get_time()/1000
        keys = key.get_pressed()

    #mov sol:
        if not movimentosol:
            if keys[K_d]:
                sol_x += 200 * dt
            if keys[K_a]:
                sol_x -= 200 * dt
            if keys[K_w]:
                sol_y -= 200 * dt
            if keys[K_s]:
                sol_y += 200 * dt
        
                    
        

        #tempo de acordo com sol_x seco:
        # if sol_x < 427:
        #     background_color = '#97d1fa'
        # elif sol_x > 854:
        #     background_color = '#011140'
        # else:
        #     background_color = '#cf7200'

        #tempo de acordo com o sol_x continuo:
        tempo = (sol_x - 30) / (1230 - 30)
        tempo = max(0, min(1, tempo))
        if tempo < 0.5:
            tempo2 = tempo* 2
            background_color = corCeu(cor_manha, cor_tarde, tempo2)
        else:
            tempo2 = (tempo - 0.5) * 2
            background_color = corCeu(cor_tarde, cor_noite, tempo2)

            



        # limpar resto nuvem andando
        window.fill(background_color)
        
        if sol_x > 1070:
            draw.circle(window, (255,255,255), (100,100), 3)
            draw.circle(window, (255,255,255), (200,80), 3)
            draw.circle(window, (255,255,255), (350,120), 3)
            draw.circle(window, (255,255,255), (500,60), 3)
            draw.circle(window, (255,255,255), (700,90), 3)
            draw.circle(window, (255,255,255), (900,70), 3)
            draw.circle(window, (255,255,255), (150,50), 3)
            draw.circle(window, (255,255,255), (250,140), 3)
            draw.circle(window, (255,255,255), (400,30), 3)
            draw.circle(window, (255,255,255), (600,150), 3)
            draw.circle(window, (255,255,255), (750,40), 3)
            draw.circle(window, (255,255,255), (950,130), 3)
            draw.circle(window, (255,255,255), (50,120), 3)
            draw.circle(window, (255,255,255), (300,60), 3)
            draw.circle(window, (255,255,255), (450,140), 3)
            draw.circle(window, (255,255,255), (650,20), 3)
            draw.circle(window, (255,255,255), (850,110), 3)
            draw.circle(window, (255,255,255), (1100,80), 3)






        # sol
        draw.circle(window,(255,196,0),(sol_x,sol_y),50)
        draw.line(window,(255,196,0),(sol_x,sol_y-50),(sol_x,sol_y-100),8) 
        draw.line(window,(255,196,0),(sol_x,sol_y+50),(sol_x,sol_y+100),8) 
        draw.line(window,(255,196,0),(sol_x-50,sol_y),(sol_x-100,sol_y),8) 
        draw.line(window,(255,196,0),(sol_x+50,sol_y),(sol_x+100,sol_y),8) 
        draw.line(window,(255,196,0),(sol_x-35,sol_y-35),(sol_x-70,sol_y-70),8)
        draw.line(window,(255,196,0),(sol_x+35,sol_y-35),(sol_x+70,sol_y-70),8)
        draw.line(window,(255,196,0),(sol_x-35,sol_y+35),(sol_x-70,sol_y+70),8)
        draw.line(window,(255,196,0),(sol_x+35,sol_y+35),(sol_x+70,sol_y+70),8)

        #limite sol:
        sol_x = max(30, min(1230, sol_x))
        sol_y = max(70, min(630, sol_y))

        #nuvem rebater: 
        if nuvem_x > margem_right:
            velocidade = -4
        if nuvem_x < margem_left: 
            velocidade = 4
        nuvem_x += velocidade

        #desenhar aqui:
        draw.rect(window,(72, 157, 37),(0,580,1280,220))
        draw.rect(window,(100, 100, 100),(250, 330, 490,250))
        draw.rect(window,(140, 72, 4),(375, 200, 365,130))
        draw.rect(window,(41, 22, 1),(325,370,100,210))
        draw.circle(window, (0,0,0), (350, 485),8)
        draw.rect(window,(4, 191, 182),(500, 385, 200, 100))
        #desenhar qualquer poligono:
        draw.polygon(window,(140, 72, 4),((250,330),(375,200),(500,330)))
        #desenhar linhas:
        draw.line(window,(0, 0, 0),(250,330),(500,330),5)
        draw.line(window,(0, 0, 0),(375,200),(250,330),5)
        draw.line(window,(0, 0, 0),(375,200),(500,330),5)
        #nuvem andando
        draw.circle(window,(255, 255, 255), (nuvem_x, 100), 50)
        draw.circle(window,(255, 255, 255), (nuvem_x + 65, 100), 50)
        draw.circle(window,(255, 255, 255), (nuvem_x + 130, 100), 50)
        draw.circle(window,(255, 255, 255), (nuvem_x + 195, 100), 50)
        #arvore
        draw.rect(window,(99, 60, 15),(1000, 420, 50,160))
        draw.circle(window,(12, 107, 20),(1025,380), 100)
        #desenhar imagem:
        window.blit(newton_img,(740,400))
        window.blit(maca_img,(1010, 390))
        window.blit(maca_img,(950, 320))
        window.blit(maca_img,(1050, 310))
        #desenhar texto:
        window.blit(newton_text,(750, 650))

        #colocar som:
        # music.play()
        

        display.update()

def pedra_papel_tesoura():
    init()

    tela = display.set_mode((1280, 960))
    display.set_caption("Pedra Papel Tesoura")

    fonte = font.SysFont(None, 40)

    #imagens
    pedra = image.load("pedra1.png")
    papel = image.load("papel1.png")
    tesoura = image.load("tesoura1.png")
    pedra = transform.scale(pedra, (120,120))
    papel = transform.scale(papel, (120,120))
    tesoura = transform.scale(tesoura, (120,120))

    #botoes
    botao_pedra = pedra.get_rect(topleft=(100, 450))
    botao_papel = papel.get_rect(topleft=(340, 450))
    botao_tesoura = tesoura.get_rect(topleft=(580, 450))

    #variasveis
    pontos_usuario = 0
    pontos_bot = 0
    escolha_usuario = ""
    escolha_bot = ""
    resultado_texto = ""
    fim = False
    texto_finalizar = fonte.render("Aperte BACKSPACE para finalizar o jogo", True, (0,0,0))
    while True:
        tela.fill((119, 125, 133))
        tela.blit(texto_finalizar, (200, 800))
        for evento in event.get():
            if evento.type == QUIT:
                return                
            #reinicio
            if evento.type == KEYDOWN:
                if evento.key == K_SPACE:
                    pontos_usuario = 0
                    pontos_bot = 0
                    escolha_usuario = ""
                    escolha_bot = ""
                    resultado_texto = ""
                    fim = False

                #acabar o jogo
        
                if evento.key == K_BACKSPACE:
                    fim = True
            if evento.type == MOUSEBUTTONDOWN and not fim:
                pos_mouse = mouse.get_pos()
                if botao_pedra.collidepoint(pos_mouse):
                    escolha_usuario = "pedra"
                elif botao_papel.collidepoint(pos_mouse):
                    escolha_usuario = "papel"
                elif botao_tesoura.collidepoint(pos_mouse):
                    escolha_usuario = "tesoura"

                #regras
                if escolha_usuario != "":
                    escolha_bot = random.choice(["pedra","papel","tesoura"])

                    if escolha_usuario == escolha_bot:
                        resultado_texto = "EMPATE"
                    elif (escolha_usuario == "pedra" and escolha_bot == "tesoura") or \
                        (escolha_usuario == "papel" and escolha_bot == "pedra") or \
                        (escolha_usuario == "tesoura" and escolha_bot == "papel"):
                        resultado_texto = "VOCÊ GANHOU A RODADA"
                        pontos_usuario += 1
                    else:
                        resultado_texto = "BOT GANHOU A RODADA"
                        pontos_bot += 1

        if escolha_usuario != "":
            disputa = fonte.render(f"{escolha_usuario}  VS  {escolha_bot}", True, (0,0,0))
            tela.blit(disputa, (250, 100))

            resultado = fonte.render(resultado_texto, True, (200,0,0))
            tela.blit(resultado, (300, 150))

        #placar
        placar = fonte.render(f"Você {pontos_usuario} x {pontos_bot} Bot", True, (0,0,0))
        tela.blit(placar, (270, 50))
        if not fim:
            tela.blit(pedra, botao_pedra)
            tela.blit(papel, botao_papel)
            tela.blit(tesoura, botao_tesoura)

        #resultado 
        texto_reinicio = fonte.render("Aperte ESPAÇO para reiniciar", True, (0,0,0))
        if fim:
            tela.blit(texto_reinicio, (200, 600))
            if pontos_usuario > pontos_bot:
                vencedor = "VOCÊ VENCEU O JOGO!"
            elif pontos_bot > pontos_usuario:
                vencedor = "BOT VENCEU O JOGO!"
            else:
                vencedor = "EMPATE!"
            texto_fim = fonte.render(vencedor, True, (0,0,0))
            tela.blit(texto_fim, (250, 250))

        display.update()



def forca():
    init()

    tela = display.set_mode((1280, 960))
    display.set_caption("Forca")
    fonte = font.SysFont(None, 50)
    palavras = ['arroz', 'batata', 'banana', 'lasanha', 'presunto']


    palavra = random.choice(palavras)
    chute_correto = ['_'] * len(palavra)
    letras_erradas = []
    vidas = 6
    caracteres_digitados = ""
    fim = False

    def desenhar_forca(vidas):
        draw.line(tela, (255,255,255), (100,500), (300,500), 5)
        draw.line(tela, (255,255,255), (200,500), (200,100), 5)
        draw.line(tela, (255,255,255), (200,100), (400,100), 5)
        draw.line(tela, (255,255,255), (400,100), (400,150), 5)

        erros = 6 - vidas

        if erros >= 1:
            draw.circle(tela, (255,255,255), (400,180), 30, 3)
        if erros >= 2:
            draw.line(tela, (255,255,255), (400,210), (400,350), 3)
        if erros >= 3:
            draw.line(tela, (255,255,255), (400,250), (350,300), 3)
        if erros >= 4:
            draw.line(tela, (255,255,255), (400,250), (450,300), 3)
        if erros >= 5:
            draw.line(tela, (255,255,255), (400,350), (350,420), 3)
        if erros >= 6:
            draw.line(tela, (255,255,255), (400,350), (450,420), 3)

    rodando = True
    while rodando:
        tela.fill((3, 78, 89))
        for evento in event.get():
            if evento.type == QUIT:
                rodando = False
            if evento.type == KEYDOWN:

                # reinicio
                if evento.key == K_SPACE:
                    palavra = random.choice(palavras)
                    chute_correto = ['_'] * len(palavra)
                    letras_erradas = []
                    vidas = 6
                    caracteres_digitados = ""
                    fim = False

                if fim == False:
                    if evento.key == K_RETURN:
                        chute = caracteres_digitados
                        if chute != "":

                            # chute da palavra
                            if len(chute) > 1:
                                if chute == palavra:
                                    chute_correto = list(palavra)
                                else:
                                    vidas -= 1

                            #chute da letra
                            else:
                                if chute in palavra:
                                    cont = 0
                                    while cont < len(palavra):
                                        if palavra[cont] == chute:
                                            chute_correto[cont] = chute
                                        cont += 1
                                else:
                                    if chute not in letras_erradas:
                                        letras_erradas.append(chute)
                                        vidas -= 1

                        caracteres_digitados = ""

                    elif evento.key == K_BACKSPACE:
                        caracteres_digitados = caracteres_digitados[:-1]
                    else:
                        caracteres_digitados += evento.unicode

        

        
        mostrar = ''
        cont = 0
        while cont < len(chute_correto):
            mostrar += chute_correto[cont] + ' '
            cont += 1

        texto = fonte.render(mostrar, True, (255,255,255))
        tela.blit(texto, (50, 50))

        # mostrar os erros
        mostrar_erradas = ''
        cont = 0
        while cont < len(letras_erradas):
            mostrar_erradas += letras_erradas[cont] + ' '
            cont += 1

        erradas = fonte.render("Erradas: " + mostrar_erradas, True, (255,0,0))
        tela.blit(erradas, (500, 120))

        

        # oque foi digitado
        entrada = fonte.render("Digite: " + caracteres_digitados, True, (255,255,255))
        tela.blit(entrada, (50, 500))

        desenhar_forca(vidas)

        
        if vidas <= 0:
            reinicio = fonte.render("Perdeu! Aperte a tecla 'ESPAÇO' para reiniciar", True, (255,0,0))
            tela.blit(reinicio, (250, 600))
            fim = True

        if '_' not in chute_correto:
            reinicio = fonte.render("Ganhou! Aperte tecla 'ESPAÇO' para reiniciar", True, (0,255,0))
            tela.blit(reinicio, (250, 600))
            fim = True





        display.update()



#pedra_papel_tesoura()
