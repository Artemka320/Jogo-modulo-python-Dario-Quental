import pygame, sys
 
pygame.init()
LARG, ALT = 800, 400
ecran = pygame.display.set_mode((LARG, ALT))
clock = pygame.time.Clock()
 
# --- Objetos ---
bola = pygame.Rect(LARG//2 - 10, ALT//2 - 10, 20, 20)
jog1 = pygame.Rect(20, ALT//2 - 50, 10, 100)
jog2 = pygame.Rect(LARG - 30, ALT//2 - 50, 10, 100)
 
vel_bx = 4
vel_by = 4
vel_jog = 5
 
pontos1 = 0
pontos2 = 0
font = pygame.font.SysFont(None, 40)
 
while True:
    # Eventos
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
 
    teclas = pygame.key.get_pressed()
 
    # Movimento do Jogador 1
    if teclas[pygame.K_w] and jog1.top > 0:
        jog1.y -= vel_jog
    if teclas[pygame.K_s] and jog1.bottom < ALT:
        jog1.y += vel_jog
 
    # Movimento do Jogador 2
    if teclas[pygame.K_UP] and jog2.top > 0:
        jog2.y -= vel_jog
    if teclas[pygame.K_DOWN] and jog2.bottom < ALT:
        jog2.y += vel_jog
 
    # Movimento da bola
    bola.x += vel_bx
    bola.y += vel_by
 
    # Colisões com paredes
    if bola.top <= 0 or bola.bottom >= ALT:
        vel_by *= -1
 
    # Colisão com jogadores
    if bola.colliderect(jog1) or bola.colliderect(jog2):
        vel_bx *= -1
 
    # Pontos
    if bola.left <= 0:
        pontos2 += 1
        bola.center = (LARG//2, ALT//2)
    if bola.right >= LARG:
        pontos1 += 1
        bola.center = (LARG//2, ALT//2)
 
    # Desenhar
    ecran.fill((0, 0, 0))
    pygame.draw.rect(ecran, (255, 255, 255), jog1)
    pygame.draw.rect(ecran, (255, 255, 255), jog2)
    pygame.draw.ellipse(ecran, (255, 255, 255), bola)
    pygame.draw.aaline(ecran, (255, 255, 255), (LARG//2, 0), (LARG//2, ALT))
 
    texto = font.render(f"{pontos1}   {pontos2}", True, (255, 255, 255))
    ecran.blit(texto, (LARG//2 - 30, 20))
 
    pygame.display.flip()
    clock.tick(60)