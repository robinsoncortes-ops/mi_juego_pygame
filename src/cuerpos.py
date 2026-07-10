import pygame
from settings import TAMANIO_BLOQUE, COLOR_HORMIGA

class Hormiga:
    def __init__(self):
        # Empezamos en el centro de la pantalla
        self.cuerpo = [[300, 300], [280, 300], [260, 300]]
        self.direccion = "DERECHA"
        self.crecer_hormiga = False

    def mover(self):
        # Clonamos la cabeza actual
        cabeza = list(self.cuerpo[0])

        # Calculamos la nueva posición de la cabeza
        if self.direccion == "ARRIBA":
            cabeza[1] -= TAMANIO_BLOQUE
        elif self.direccion == "ABAJO":
            cabeza[1] += TAMANIO_BLOQUE
        elif self.direccion == "IZQUIERDA":
            cabeza[0] -= TAMANIO_BLOQUE
        elif self.direccion == "DERECHA":
            cabeza[0] += TAMANIO_BLOQUE

        # Insertamos la nueva cabeza
        self.cuerpo.insert(0, cabeza)

        # Si no ha comido, eliminamos el último segmento para simular movimiento
        if not self.crecer_hormiga:
            self.cuerpo.pop()
        else:
            self.crecer_hormiga = False

    def cambiar_direccion(self, nueva_direccion):
        # Evitamos que se mueva en la dirección opuesta directamente
        opuestos = {"ARRIBA": "ABAJO", "ABAJO": "ARRIBA", "IZQUIERDA": "DERECHA", "DERECHA": "IZQUIERDA"}
        if nueva_direccion != opuestos.get(self.direccion):
            self.direccion = nueva_direccion

    def dibujar(self, superficie):
        for segmento in self.cuerpo:
            pygame.draw.rect(superficie, COLOR_HORMIGA, (segmento[0], segmento[1], TAMANIO_BLOQUE, TAMANIO_BLOQUE))