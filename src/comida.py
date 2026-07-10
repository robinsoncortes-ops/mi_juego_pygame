import random
import pygame
from settings import ANCHO_PANTALLA, ALTO_PANTALLA, TAMANIO_BLOQUE, COLOR_COMIDA

class Comida:
    def __init__(self):
        self.posicion = [0, 0]
        self.generar_nueva_posicion()

    def generar_nueva_posicion(self):
        # Aseguramos que la comida aparezca alineada a la cuadrícula
        x = random.randint(0, (ANCHO_PANTALLA // TAMANIO_BLOQUE) - 1) * TAMANIO_BLOQUE
        y = random.randint(0, (ALTO_PANTALLA // TAMANIO_BLOQUE) - 1) * TAMANIO_BLOQUE
        self.posicion = [x, y]

    def dibujar(self, superficie):
        pygame.draw.rect(superficie, COLOR_COMIDA, (self.posicion[0], self.posicion[1], TAMANIO_BLOQUE, TAMANIO_BLOQUE))
