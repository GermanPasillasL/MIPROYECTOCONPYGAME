# ============================================================
# AVANCE PYGAME - Audio + secuencia de imágenes
# Autor: German Pasillas Lizarraga
# Materia: Lógica de Programación - CESUN Universidad
# ============================================================
# Descripción: reproduce música de fondo en loop y muestra una
# secuencia de imágenes que cambian solas cada cierto tiempo
# (temporizador con pygame.time.get_ticks()).
# ============================================================

import os
import pygame

# Carpeta donde vive este archivo: así las rutas funcionan
# aunque ejecutes el programa desde otra carpeta.
BASE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(BASE, "media")

# ------------------------------------------------------------
# 1. INICIALIZACIÓN
# ------------------------------------------------------------
pygame.init()
pygame.mixer.init()

ANCHO, ALTO = 1280, 720
screen = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Avance Pygame - Audio e Imágenes")
clock = pygame.time.Clock()
running = True

# ------------------------------------------------------------
# 2. AUDIO
# ------------------------------------------------------------
pygame.mixer.music.load(os.path.join(MEDIA, "alexzavesa-calm-elegant-logo-519008.mp3"))
pygame.mixer.music.play(-1)  # -1 = en loop

# ------------------------------------------------------------
# 3. IMÁGENES (se guardan en una lista)
# ------------------------------------------------------------
archivos = ["heroe.png", "aventura.png", "reciclaje.png"]

imagenes = []
for nombre in archivos:
    img = pygame.image.load(os.path.join(MEDIA, nombre)).convert()
    img = pygame.transform.scale(img, (ANCHO, ALTO))  # ajusta a 1280x720
    imagenes.append(img)

# ------------------------------------------------------------
# 4. TEMPORIZADOR
# ------------------------------------------------------------
indice = 0               # imagen que se muestra ahora
INTERVALO = 3000         # milisegundos (3 segundos)
ultimo_cambio = pygame.time.get_ticks()

# ------------------------------------------------------------
# 5. BUCLE PRINCIPAL
# ------------------------------------------------------------
while running:
    # (A) Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # (B) Lógica: cambiar de imagen cada INTERVALO
    ahora = pygame.time.get_ticks()
    if ahora - ultimo_cambio >= INTERVALO:
        indice = (indice + 1) % len(imagenes)  # al llegar al final, vuelve a la primera
        ultimo_cambio = ahora

    # (C) Dibujo
    screen.blit(imagenes[indice], (0, 0))
    pygame.display.flip()

    clock.tick(60)

# ------------------------------------------------------------
# 6. CIERRE
# ------------------------------------------------------------
pygame.quit()
