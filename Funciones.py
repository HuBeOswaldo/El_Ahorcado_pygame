import math
import os
import pygame
import unicodedata

def normalizar_letra(letra):
    letra = letra.lower()
    letra = unicodedata.normalize('NFD', letra)
    letra = letra.encode('ascii', 'ignore').decode("utf-8")
    return letra


def texto_con_animacion(screen, text, base_y, angle, font, amplitude=30, speed=0.05, color=(0, 0, 0)):
    """
    Dibuja un texto que oscila verticalmente con función seno.
    """
    offset_y = math.sin(angle) * amplitude
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(640, base_y + offset_y))
    screen.blit(text_surface, text_rect)
    return angle + speed


def animar_fondo(screen, frames, current_frame, frame_counter, frame_delay):
    """Dibuja el fondo animado y actualiza el frame actual."""
    screen.blit(frames[current_frame], (0, 0))
    frame_counter += 1
    if frame_counter >= frame_delay:
        frame_counter = 0
        current_frame = (current_frame + 1) % len(frames)
    return current_frame, frame_counter


def cargar_frames(carpeta, cantidad, ancho=1280, alto=720):
    """
    Carga y escala una lista de imágenes desde una carpeta.
    """
    frames = []
    for i in range(cantidad):
        path = os.path.join(carpeta, f"{i}.png")
        image = pygame.image.load(path).convert_alpha()
        image = pygame.transform.scale(image, (ancho, alto))
        frames.append(image)
    return frames


def boton_con_animacion(screen, texto, base_y, angle, font, ancho=200, alto=60, 
                     color_btn=(70, 130, 180), color_texto=(255, 255, 255), amplitude=30, speed=0.05):
    """
    Dibuja un botón con texto que oscila verticalmente con función seno.
    """
    offset_y = math.sin(angle) * amplitude
    y = base_y + offset_y
    x = (screen.get_width() - ancho) // 2
    boton_rect = pygame.Rect(x, y - alto // 2, ancho, alto)

    pygame.draw.rect(screen, color_btn, boton_rect, border_radius=12)

    text_surf = font.render(texto, True, color_texto)
    text_rect = text_surf.get_rect(center=boton_rect.center)
    screen.blit(text_surf, text_rect)

    return angle + speed, boton_rect


def boton_jugar_de_nuevo(screen, texto, x, y, angle, font_base, ancho=200, alto=60):
    amplitude = 15
    offset_y = amplitude * math.sin(math.radians(angle))
    
    rect = pygame.Rect(0, 0, ancho, alto)
    rect.bottomright = (x, y + offset_y)
    
    pygame.draw.rect(screen, (100, 200, 100), rect, border_radius=12)
    pygame.draw.rect(screen, (0, 150, 0), rect, 3, border_radius=12)
    

    font_btn = pygame.font.Font(None, 35)
    text_surf = font_btn.render(texto, True, (0, 0, 0))
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)
    
    return rect
