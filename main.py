import pygame
import sys
from settings import ANCHO_PANTALLA, ALTO_PANTALLA, COLOR_FONDO, FPS, COLOR_TEXTO
from src.cuerpos import Hormiga
from src.comida import Comida

def main():
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO_PANTALLA, ALTO_PANTALLA))
    pygame.display.set_caption("El Juego de la Hormiga")
    reloj = pygame.time.Clock()
    fuente = pygame.font.SysFont("Arial", 25)

    # Inicializar objetos
    hormiga = Hormiga()
    comida = Comida()
    puntuacion = 0
    jugando = True

    while jugando:
        # 1. Capturar Eventos del Teclado
        for evento in pygame.get_event_loop() if hasattr(pygame, 'get_event_loop') else pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    hormiga.cambiar_direccion("ARRIBA")
                elif evento.key == pygame.K_DOWN:
                    hormiga.cambiar_direccion("ABAJO")
                elif evento.key == pygame.K_LEFT:
                    hormiga.cambiar_direccion("IZQUIERDA")
                elif evento.key == pygame.K_RIGHT:
                    hormiga.cambiar_direccion("DERECHA")

        # 2. Actualizar lógica del juego
        hormiga.mover()

        # Colisión con la comida
        if hormiga.cuerpo[0] == comida.posicion:
            hormiga.crecer_hormiga = True
            comida.generar_nueva_posicion()
            puntuacion += 1

        # Colisión con los bordes de la pantalla
        cabeza = hormiga.cuerpo[0]
        if cabeza[0] < 0 or cabeza[0] >= ANCHO_PANTALLA or cabeza[1] < 0 or cabeza[1] >= ALTO_PANTALLA:
            jugando = False

        # Colisión con su propio cuerpo
        if cabeza in hormiga.cuerpo[1:]:
            jugando = False

        # 3. Dibujar en la pantalla
        pantalla.fill(COLOR_FONDO)
        hormiga.dibujar(pantalla)
        comida.dibujar(pantalla)

        # Mostrar puntuación
        texto_score = fuente.render(f"Hojas: {puntuacion}", True, COLOR_TEXTO)
        pantalla.blit(texto_score, (10, 10))

        pygame.display.flip()
        reloj.tick(FPS)

    print(f"Fin del juego. ¡Tu hormiga recolectó {puntuacion} hojas!")
    pygame.quit()

if __name__ == "__main__":
    main()
