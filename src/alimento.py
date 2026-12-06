# Proyecto Snake - UIDE 2026
# Generación de alimentos

import pygame
import random
from configuracion import *

class Alimento:

    def __init__(self):
        self.posicion = self.generar_posicion()

    def generar_posicion(self, cuerpo=()):
        posiciones = [
            (x, y)
            for x in range(0, ANCHO, TAMANO_BLOQUE)
            for y in range(0, ALTO, TAMANO_BLOQUE)
            if (x, y) not in cuerpo
        ]

        if not posiciones:
            return None

        return random.choice(posiciones)

    def regenerar(self, cuerpo=()):
        self.posicion = self.generar_posicion(cuerpo)

    def dibujar(self, pantalla):
        if self.posicion is not None:
            x, y = self.posicion

            pygame.draw.rect(
                pantalla,
                ROJO,
                (x, y, TAMANO_BLOQUE, TAMANO_BLOQUE)
            )
