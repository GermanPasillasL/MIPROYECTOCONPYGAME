# ============================================================
# AVANCE PYGAME - Audio + secuencia de imágenes
# Autor: German Pasillas Lizarraga
# Materia: Lógica de Programación - CESUN Universidad
# =======# ============================================================

import os
import sys
import glob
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
fuente = pygame.font.SysFont("arial", 24)
running = True

# ------------------------------------------------------------
# 2. AUDIO
# ------------------------------------------------------------
pygame.mixer.music.load(os.path.join(MEDIA, "alexzavesa-calm-elegant-logo-519008.mp3"))
pygame.mixer.music.play(-1)  # -1 = en loop
pausada = False              # estado de la música

# ------------------------------------------------------------
# 3. IMÁGENES: carga todas las .png/.jpg que haya en media/
# ------------------------------------------------------------
rutas = []
for patron in ("*.png", "*.jpg", "*.jpeg"):
    rutas += glob.glob(os.path.join(MEDIA, patron))
rutas.sort()

imagenes = []
for ruta in rutas:
    img = pygame.image.load(ruta).convert()
    img = pygame.transform.scale(img, (ANCHO, ALTO))  # ajusta a 1280x720
    imagenes.append(img)

if not imagenes:
    print("No hay imágenes en la carpeta media/. Agrega al menos una .png o .jpg")
    pygame.quit()
    sys.exit()

# ------------------------------------------------------------
# 4. TEMPORIZADOR
# ------------------------------------------------------------
indice = 0
INTERVALO = 3000  # milisegundos (3 segundos)
ultimo_cambio = pygame.time.get_ticks()

# ------------------------------------------------------------
# 5. BUCLE PRINCIPAL
# ------------------------------------------------------------
while running:
    # (A) Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_p:          # P pausa / reanuda la música
                if pausada:
                    pygame.mixer.music.unpause()
                else:
                    pygame.mixer.music.pause()
                pausada = not pausada

    # (B) Lógica: cambiar de imagen cada INTERVALO
    ahora = pygame.time.get_ticks()
    if ahora - ultimo_cambio >= INTERVALO:
        indice = (indice + 1) % len(imagenes)  # al llegar al final, vuelve a la primera
        ultimo_cambio = ahora

    # (C) Dibujo
    screen.blit(imagenes[indice], (0, 0))

    estado = "Música: PAUSADA" if pausada else "Música: sonando"
    texto = fuente.render(estado + "   |   P: pausar/reanudar   |   ESC: salir", True, (255, 255, 255))
    fondo = pygame.Surface((texto.get_width() + 24, texto.get_height() + 14), pygame.SRCALPHA)
    fondo.fill((0, 0, 0, 150))
    screen.blit(fondo, (12, ALTO - fondo.get_height() - 12))
    screen.blit(texto, (24, ALTO - fondo.get_height() - 5))

    pygame.display.flip()
    clock.tick(60)

# ------------------------------------------------------------
# 6. CIERRE
# ------------------------------------------------------------
pygame.quit()