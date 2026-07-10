import pygame
from settings import ANCHO_PANTALLA, COLOR_TEXTO, COLOR_HUD_BG

class HUD:
    def __init__(self):
        self.puntos = 0
        self.compañeras_salvadas = 0
        self.fuente = pygame.font.SysFont("Arial", 22, bold=True)
        self.mensaje_final = ""

    def dibujar(self, superficie):
        alto_hud = 50
        # Dibujar barra de fondo
        pygame.draw.rect(superficie, COLOR_HUD_BG, (0, 0, ANCHO_PANTALLA, alto_hud))
        pygame.draw.line(superficie, COLOR_TEXTO, (0, alto_hud), (ANCHO_PANTALLA, alto_hud), 2)
        
        # Mostrar textos en pantalla
        texto_puntos = self.fuente.render(f"Puntos: {self.puntos}", True, COLOR_TEXTO)
        texto_fila = self.fuente.render(f"En la Fila: {self.compañeras_salvadas}", True, COLOR_TEXTO)
        
        superficie.blit(texto_puntos, (20, 12))
        superficie.blit(texto_fila, (200, 12))
        
        # Mensaje si logras ganar
        if self.mensaje_final:
            texto_msg = self.fuente.render(self.mensaje_final, True, (20, 150, 20))
            superficie.blit(texto_msg, (450, 12))