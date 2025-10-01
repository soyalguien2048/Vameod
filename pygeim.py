import pygame
import random

# Inicializar Pygame
pygame.init()

# Dimensiones de la ventana
ANCHO = 600
ALTO = 400
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Evita el Cuadro Rojo")

# Colores
AZUL = (0, 0, 255)
ROJO = (255, 0, 0)
NEGRO = (0, 0, 0)

# Jugador
jugador = pygame.Rect(300, 350, 50, 50)
velocidad_jugador = 5

# Enemigo
enemigo = pygame.Rect(random.randint(0, ANCHO-50), 0, 50, 50)
velocidad_enemigo = 7

# Reloj
reloj = pygame.time.Clock()

# Juego activo
corriendo = True

# Bucle principal
while corriendo:
    reloj.tick(60)  # 60 FPS
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # Teclas presionadas
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and jugador.left > 0:
        jugador.x -= velocidad_jugador
    if teclas[pygame.K_RIGHT] and jugador.right < ANCHO:
        jugador.x += velocidad_jugador
    if teclas[pygame.K_UP] and jugador.top > 0:
        jugador.y -= velocidad_jugador
    if teclas[pygame.K_DOWN] and jugador.bottom < ALTO:
        jugador.y += velocidad_jugador

    # Mover enemigo
    enemigo.y += velocidad_enemigo

    # Reiniciar enemigo si sale de la pantalla
    if enemigo.top > ALTO:
        enemigo.x = random.randint(0, ANCHO - 50)
        enemigo.y = 0

    # Detectar colisión
    if jugador.colliderect(enemigo):
        print("¡Perdiste!")
        corriendo = False

    # Dibujar
    ventana.fill(NEGRO)
    pygame.draw.rect(ventana, AZUL, jugador)
    pygame.draw.rect(ventana, ROJO, enemigo)
    pygame.display.flip()

pygame.quit()
