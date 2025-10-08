import pygame
import random

# ---------------------------------------------------------------------------------------------------

# Inicializar Pygame
pygame.init()

# ---------------------------------------------------------------------------------------------------

# Dimensiones de la ventana
ANCHO = 800
ALTO = 400
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("La Vuelta al Mundo En 80 Dias")

# ---------------------------------------------------------------------------------

# Definir fuente y tamaño
fuente = pygame.font.SysFont("Arial", 20)

# Texto largo
texto_largo = (
    "En la Inglaterra del siglo XVIII, un caballero inglés, Phileas Fogg, mientras jugaba a las cartas "
    "apostó con sus amigos que podía dar la vuelta al mundo en 80 días, una hazaña que parece descabellada "
    "pero que Phileas defiende que es capaz de hacer."
)

# Variable para el texto que el usuario escriba
texto_input = ""

# ---------------------------------------------------------------------------------

def dibujar_texto(superficie, texto, fuente, x, y, color=(255, 0, 0), alineacion="izquierda"):
    """
    Dibuja un texto largo en varias líneas dentro de la superficie dada.
    """
    palabras = texto.split(" ")
    linea = ""
    pos_y = y

    for palabra in palabras:
        if fuente.size(linea + palabra)[0] < ANCHO - x * 2:
            linea += palabra + " "
        else:
            superficie_texto = fuente.render(linea, True, color)
            rect = superficie_texto.get_rect()

            if alineacion == "centro":
                rect.centerx = ANCHO // 2
            elif alineacion == "derecha":
                rect.right = ANCHO - x
            else:
                rect.x = x

            rect.y = pos_y
            superficie.blit(superficie_texto, rect)

            pos_y += fuente.get_linesize()
            linea = palabra + " "

    if linea:
        superficie_texto = fuente.render(linea, True, color)
        rect = superficie_texto.get_rect()

        if alineacion == "centro":
            rect.centerx = ANCHO // 2
        elif alineacion == "derecha":
            rect.right = ANCHO - x
        else:
            rect.x = x

        rect.y = pos_y
        superficie.blit(superficie_texto, rect)

# ---------------------------------------------------------------------------------

corriendo = True

while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

        # Captura de texto dentro de la ventana
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN:
                print("Texto ingresado:", texto_input)  # lo manda a la consola
                texto_input = ""  # limpia la entrada
            elif evento.key == pygame.K_BACKSPACE:
                texto_input = texto_input[:-1]
            else:
                texto_input += evento.unicode

    ventana.fill((0, 0, 0))  # fondo negro

    # Dibujar el texto narrativo
    dibujar_texto(ventana, texto_largo, fuente, 20, 50, color=(255, 0, 0), alineacion="centro")

    # Dibujar lo que el usuario escribe
    superficie_input = fuente.render(">> " + texto_input, True, (0, 255, 0))
    ventana.blit(superficie_input, (20, ALTO - 40))

    pygame.display.flip()

<<<<<<< HEAD
pygame.quit()
=======
pygame.quit()
#prueba de github desde el celu 
>>>>>>> 241c7f2e1f168a0004c9cdd03e5a095b65cb1624
