import random
import pygame

pygame.init()

largura, altura = 400, 600
tela = pygame.display.set_mode((largura,altura))
clock = pygame.time.Clock()

#---- carregar imagens------
img_jogador = pygame.image.load("jogador.png")
img_jogador = pygame.transform.scale(img_jogador, (40, 40)) #redimensiona a imagem

carros = [
    pygame.transform.scale(pygame.image.load("carro1.png"), (40, 40)),
    pygame.transform.scale(pygame.image.load("carro2.png"), (40, 40)),
    pygame.transform.scale(pygame.image.load("carro3.png"), (40, 40)),
    pygame.transform.scale(pygame.image.load("carro4.png"), (40, 40))
]

jogador = pygame.Rect(180, 500, 40, 40)
velocidade = 5
obstaculos = []

def criar_obstaculo():
    x = random.randint(0, largura -40)#valor minimo e maximo menos o tamanho do bloco
    carro_img = random.choice(carros) # escolhe aleatoriamente
    rect = pygame.Rect(x, -40, 40, 40)
    return {"rect": rect, "img": carro_img} # retorna o dicionario de carros


rodando = True
while rodando:
    tela.fill((40,40,40)) #cor da tela

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and jogador.left > 0:
        jogador.x -= velocidade

    if teclas[pygame.K_RIGHT] and jogador.right < largura:
        jogador.x += velocidade

    if teclas[pygame.K_UP] and jogador.top > 0:
        jogador.y -= velocidade

    if teclas[pygame.K_DOWN] and jogador.bottom < altura:
        jogador.y += velocidade

    if random.randint(1, 30) == 1:
        obstaculos.append(criar_obstaculo()) #sorteia a criação de obstáculo

    for obstaculo in obstaculos:
        obstaculo["rect"].y += 5
        if obstaculo["rect"].colliderect(jogador):
            rodando = False

        #desenhar o obstaculo
        tela.blit(obstaculo["img"], obstaculo["rect"])

    obstaculos = [obstaculo for obstaculo in obstaculos if obstaculo["rect"].y < altura] # remove o obstaculo que ultrapassar o altura da pag.

    tela.blit(img_jogador, jogador)
    pygame.display.flip() #loop para ficar sempre aparecendo
    clock.tick(60) # Frames por segundo

pygame.quit()
