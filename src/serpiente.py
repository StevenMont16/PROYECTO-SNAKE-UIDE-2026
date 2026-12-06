
# Proyecto Snake - UIDE 2026
# Movimiento y crecimiento de la serpiente

import pygame
from configuracion import *


class Serpiente:

    def __init__(self):
        self.cuerpo = [(ANCHO // 2, ALTO // 2)]
        self.direccion = (TAMANO_BLOQUE, 0)
        self.crecer = False

    def mover(self):
        x, y = self.cuerpo[0]
        dx, dy = self.direccion

        nueva_cabeza = (x + dx, y + dy)
        self.cuerpo.insert(0, nueva_cabeza)

        if not self.crecer:
            self.cuerpo.pop()
        else:
            self.crecer = False

    def cambiar_direccion(self, direccion):
        dx, dy = self.direccion

        if direccion != (-dx, -dy):
            self.direccion = direccion

    def aumentar_longitud(self):
        self.crecer = True

    def dibujar(self, pantalla):
        for x, y in self.cuerpo:
            pygame.draw.rect(
                pantalla,
                VERDE,
                (x, y, TAMANO_BLOQUE, TAMANO_BLOQUE)
            )
