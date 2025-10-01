import pygame

pygame.init()

# Ventana
ANCHO, ALTO = 800, 400
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("La Vuelta al Mundo En 80 Dias")

# Fuente
fuente = pygame.font.SysFont("Arial", 20)

# Texto con marcador {nombre}
texto_base = (
    "En la Inglaterra del siglo XVIII, un caballero inglés, Phileas Fogg, mientras jugaba a las cartas "
    "apostó con sus amigos que podía dar la vuelta al mundo en 80 días. "
    "¿Serás capaz de darle la vuelta al mundo, señor {nombre}?"
)

# Variable para guardar lo que escribe el usuario
nombre = ""
escribiendo = True  # mientras no presione Enter

# ---------------------------------------------------------------------------------

def dibujar_texto(superficie, texto, fuente, x, y, color=(255, 0, 0), alineacion="izquierda"):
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

        if evento.type == pygame.KEYDOWN and escribiendo:
            if evento.key == pygame.K_RETURN:
                escribiendo = False  # termina la edición
                print("Nombre guardado:", nombre)
            elif evento.key == pygame.K_BACKSPACE:
                nombre = nombre[:-1]
            else:
                nombre += evento.unicode

    ventana.fill((0, 0, 0))

    # Si aún escribe, mostramos el texto con el marcador vacío
    if escribiendo:
        texto = texto_base.format(nombre="___")  # espacio en blanco
    else:
        texto = texto_base.format(nombre=nombre)  # nombre real

    # Dibujar texto narrativo
    dibujar_texto(ventana, texto, fuente, 20, 50, color=(255, 0, 0), alineacion="centro")

    # Si está escribiendo, mostrar lo que escribe abajo
    if escribiendo:
        superficie_input = fuente.render(">> " + nombre, True, (0, 255, 0))
        ventana.blit(superficie_input, (20, ALTO - 40))

    pygame.display.flip()

pygame.quit()