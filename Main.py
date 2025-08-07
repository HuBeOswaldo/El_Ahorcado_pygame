import pygame
from Funciones import *
from faker import Faker
import string


pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("No me cuelgues!")
clock = pygame.time.Clock()
running = True

# Se hace instancia de faker con palabras en español de México
faker = Faker("es_MX")
# Se carga las imagenes para el fondo de la pantalla de inicio de la carpeta Imagenes
frames = cargar_frames("Imagenes", 11)
# Se usa el estilo por defecto de pygame para el texto
font = pygame.font.Font(None, 90)
# Variables para la animación
angle = 0
current_frame = 0
frame_delay = 15
frame_counter = 0

estado = "menu"
btn_rect = None

palabra_original = ""
palabra = ""
letras_adivinadas = set()
intentos = 0
max_intentos = 10
btn_reiniciar_rect = None  

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos
            if estado == "menu" and btn_rect and btn_rect.collidepoint(mouse_pos):
                estado = "juego"
                # Generar una nueva palabra al inciar el juego
                palabra_original = faker.word().lower()
                # Normalizar la palabra para el juego por si tiene acentos.
                palabra = ''.join(normalizar_letra(c) for c in palabra_original)
                letras_adivinadas = set()
                intentos = 0
            # Genera una nueva palabra al dar en el bton jugar de nuevo
            elif estado == "juego" and btn_reiniciar_rect and btn_reiniciar_rect.collidepoint(mouse_pos):
                palabra_original = faker.word().lower()
                palabra = ''.join(normalizar_letra(c) for c in palabra_original)
                letras_adivinadas = set()
                intentos = 0
                estado = "juego"
        # Se lee la letra del teclado ingresada por el usuario.
        elif event.type == pygame.KEYDOWN and estado == "juego":
            letra = normalizar_letra(event.unicode)
            if letra in string.ascii_lowercase and letra not in letras_adivinadas:
                if letra in palabra:
                    letras_adivinadas.add(letra)
                else:
                    letras_adivinadas.add(letra)
                    intentos += 1
    # fondo en blanco base
    screen.fill("white")
    # Si esta en el menu usar la animacion de fondo y el texto animado
    if estado == "menu":
        current_frame, frame_counter = animar_fondo(screen, frames, current_frame, frame_counter, frame_delay)
        angle = texto_con_animacion(screen, "No Me Cuelgues", 70, angle, font)
        angle, btn_rect = boton_con_animacion(screen, "Jugar", 400, angle, font, ancho=280, alto=80)
    # Si esta en el juego dibujar el fondo y el texto del juego
    elif estado == "juego":
        screen.blit(frames[min(intentos, max_intentos)], (-40, 0))
        #Logica para mostrar la lestras adivinadas
        display_word = ""
        for c_original in palabra_original:
            c = normalizar_letra(c_original)
            if c in letras_adivinadas:
                display_word += c_original + " "
            else:
                display_word += "_ "

        word_surface = font.render(display_word.strip(), True, (0, 0, 0))
        word_rect = word_surface.get_rect(center=(640, 550))
        screen.blit(word_surface, word_rect)
        # Si se te cabaron los intentso mostrar mensaje perdiste
        if intentos >= max_intentos:
            angle = texto_con_animacion(screen, f"¡Perdiste! La palabra era: {palabra_original}", 70, angle, font, amplitude=40, color=(255, 0, 0))
            btn_reiniciar_rect = boton_jugar_de_nuevo(screen, "Jugar de nuevo", 1260, 700, angle, font)
        # Si se adivino la palabra mostrar mensaje ganaste
        elif all(normalizar_letra(c) in letras_adivinadas for c in palabra_original):
            angle = texto_con_animacion(screen, "¡Ganaste!", 70, angle, font, amplitude=40, color=(0, 180, 0))
            btn_reiniciar_rect = boton_jugar_de_nuevo(screen, "Jugar de nuevo", 1260, 700, angle, font)
        else:
            btn_reiniciar_rect = None

    pygame.display.flip()
    clock.tick(30)
