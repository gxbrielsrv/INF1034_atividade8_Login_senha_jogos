from main import *
from pygame import *
import sys 

init()

tela = display.set_mode((1280,960))
display.set_caption("Login")
fonte = font.SysFont(None, 50)

#variaveis

ativoEmail = False
ativoSenha = False
email = ""
senha = ""
telaAtual = "login"
caixaLogin = Rect(150, 200, 500, 50)
caixaSenha = Rect(150, 270, 500, 50)
tentouLogin = False

rodando = True

while rodando:

    if telaAtual == "login":

        tela.fill((255,255,255))
        
        for evento in event.get():

            if evento.type == QUIT:
                rodando = False
            if evento.type == MOUSEBUTTONDOWN:

                if caixaSenha.collidepoint(evento.pos):
                    ativoSenha = True 
                    ativoEmail = False
                elif caixaLogin.collidepoint(evento.pos):
                    ativoEmail = True 
                    ativoSenha = False
                else:
                    ativoSenha = False
                    ativoEmail = False

            if evento.type == KEYDOWN and ativoEmail:
                if evento.key == K_BACKSPACE:
                    email = email[:-1]
                elif evento.key == K_RETURN:
                    tentouLogin = True
                    if valida_email(email) and valida_senha(senha):
                        telaAtual = "menu"
                else:
                    email += evento.unicode


            if evento.type == KEYDOWN and ativoSenha:
                if evento.key == K_BACKSPACE:
                    senha = senha[:-1]
                elif evento.key == K_RETURN:
                    tentouLogin = True
                    if valida_email(email) and valida_senha(senha):
                        telaAtual = "menu"
                else:
                    senha += evento.unicode


        senha_superficie = fonte.render(criptografa_senha(senha), True,(0,0,0))
        email_superficie = fonte.render(email, True,(0,0,0))
        emailMsg = fonte.render('Email:', True, (0,0,0))
        senhaMsg = fonte.render('Senha:', True, (0,0,0))

        draw.rect(tela,(128, 128, 128),(150, 200, 500, 50))
        draw.rect(tela,(128, 128, 128),(150, 270, 500, 50))
        tela.blit(emailMsg,(caixaLogin.x - 120, caixaLogin.y +5))
        tela.blit(senhaMsg,(caixaSenha.x - 120, caixaSenha.y +5))
        tela.blit(email_superficie,(caixaLogin.x + 5,caixaLogin.y + 5 ))
        tela.blit(senha_superficie,(caixaSenha.x + 5, caixaSenha.y + 5))

        if tentouLogin:

            if valida_email(email) == False:
                erroEmail = fonte.render('Email incorreto', True, (255,0,0))
                tela.blit(erroEmail,(caixaLogin.x +520, caixaLogin.y +5))
            if valida_senha(senha) == False:
                erroSenha = fonte.render('Senha incorreta', True, (255,0,0))
                tela.blit(erroSenha,(caixaSenha.x +520, caixaSenha.y +5))

    elif telaAtual == "menu":
        tela.fill((97, 53, 242))
        textoMenu = fonte.render("LOGIN FEITO COM SUCESSO", True, (0,0,0))
        tela.blit(textoMenu,(300,300))
        textoCasinha = fonte.render("APERTE 1 PARA ABRIR A CASINHA", True, (0,0,0))
        tela.blit(textoCasinha,(300,400))
        textoJokenpo = fonte.render("APERTE 2 PARA JOGAR PEDRA, PAPEL OU TESOURA", True, (0,0,0))
        tela.blit(textoJokenpo,(300,500))
        textoForca = fonte.render("APERTE 3 PARA JOGAR O JOGO DA FORCA", True, (0,0,0))
        tela.blit(textoForca,(300,600))

        for evento in event.get():

            if evento.type == QUIT:
                rodando = False
            if evento.type == KEYDOWN:
                if evento.key == K_1:
                    telaAtual = "casinha"
                elif evento.key == K_2:
                    telaAtual = "jokenpo"
                elif evento.key == K_3:
                    telaAtual = "forca"
                

    elif telaAtual == "casinha":
        display.quit()
        casinha_pygame()
        display.init()
        tela = display.set_mode((1280,960))
        telaAtual = "menu"

    elif telaAtual == "jokenpo":
        display.quit()
        pedra_papel_tesoura()
        display.init()
        tela = display.set_mode((1280,960))
        telaAtual = "menu"

    elif telaAtual == "forca":
        display.quit()
        forca()
        display.init()
        tela = display.set_mode((1280,960))
        telaAtual = "menu"

    display.update()

