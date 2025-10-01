import pygame

pygame.init()

# Pantalla

pantalla = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Pong con pelota")

# Colores y velocidad
NEGRO = (0, 0, 0)
VEL_JUGADOR = 5
VEL_PELOTA = 5

# Clase Paleta
class Padel:
    def __init__(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def draw(self):
        pygame.draw.rect(pantalla, "white", (self.x, self.y, self.w, self.h))

    def move(self, up_key, down_key):
        keys = pygame.key.get_pressed()
        if keys[up_key] and self.y > 0:
            self.y -= VEL_JUGADOR
        if keys[down_key] and self.y + self.h < 400:
            self.y += VEL_JUGADOR

# Clase Pelota
class Pelota:
    def __init__(self, x, y, radio):
        self.x = x
        self.y = y
        self.radio = radio
        self.vel_x = VEL_PELOTA
        self.vel_y = VEL_PELOTA

    def draw(self):
        pygame.draw.circle(pantalla, "white", (int(self.x), int(self.y)), self.radio)

    def mover(self):
        self.x += self.vel_x
        self.y += self.vel_y

        # Rebote arriba/abajo
        if self.y - self.radio <= 0 or self.y + self.radio >= 400:
            self.vel_y *= -1

        # Rebote en los bordes laterales (reinicio)
        if self.x < 0 or self.x > 800:
            self.reiniciar()

    def reiniciar(self):
        self.x = 800 // 2
        self.y = 400 // 2
        self.vel_x *= -1  # Cambia dirección al reiniciar

    def colisiona_con(self, padel):
        return (
            self.x - self.radio < padel.x + padel.w and
            self.x + self.radio > padel.x and
            self.y + self.radio > padel.y and
            self.y - self.radio < padel.y + padel.h
        )


# Crear objetos
p1 = Padel(10, 150, 20, 100)
p2 = Padel(770, 150, 20, 100)
pelota = Pelota(800 // 2, 400 // 2, 10)

# Bucle principal
funcionando = True
reloj = pygame.time.Clock()

while funcionando:
    reloj.tick(60)
    pantalla.fill(NEGRO)

    # Dibujar objetos
    p1.draw()
    p2.draw()
    pelota.draw()

    # Mover paletas y pelota
    p1.move(pygame.K_w, pygame.K_s)
    p2.move(pygame.K_UP, pygame.K_DOWN)
    pelota.mover()

    # Colisiones con paletas
    if pelota.colisiona_con(p1) or pelota.colisiona_con(p2):
        pelota.vel_x *= -1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            funcionando = False

    pygame.display.update()

pygame.quit()