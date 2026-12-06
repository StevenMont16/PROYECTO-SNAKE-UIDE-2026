# Proyecto Snake - UIDE 2026
# Control general del videojuego
# Autor: Steven Montalvo

import pygame
from configuracion import *
from serpiente import Serpiente
from alimento import Alimento


class Juego:

    def __init__(self):
        pygame.init()

        self.pantalla = pygame.display.set_mode((ANCHO, ALTO))
        pygame.display.set_caption(TITULO)

        self.reloj = pygame.time.Clock()
        self.fuente = pygame.font.SysFont("Arial", 32)

        self.serpiente = Serpiente()
        self.alimento = Alimento()
        self.alimento.regenerar(self.serpiente.cuerpo)

        self.puntuacion = 0
        self.ejecutando = True
        self.fin_juego = False
        self.mensaje = "Fin del juego"
    # Reiniciar la partida
    def reiniciar(self):
        self.serpiente = Serpiente()
        self.alimento = Alimento()
        self.alimento.regenerar(self.serpiente.cuerpo)
        self.puntuacion = 0
        self.fin_juego = False
        self.mensaje = "Fin del juego"
    # Control del teclado
    def eventos(self):
        direcciones = {
            pygame.K_UP: (0, -TAMANO_BLOQUE),
            pygame.K_DOWN: (0, TAMANO_BLOQUE),
            pygame.K_LEFT: (-TAMANO_BLOQUE, 0),
            pygame.K_RIGHT: (TAMANO_BLOQUE, 0)
        }

        cambio_realizado = False

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                self.ejecutando = False

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_ESCAPE:
                    self.ejecutando = False
                elif evento.key == pygame.K_r and self.fin_juego:
                    self.reiniciar()
                elif (
                    evento.key in direcciones
                    and not cambio_realizado
                    and not self.fin_juego
                ):
                    self.serpiente.cambiar_direccion(
                        direcciones[evento.key]
                    )
                    cambio_realizado = True

    # Actualización del videojuego
    def actualizar(self):

        if self.fin_juego:
            return

        x, y = self.serpiente.cuerpo[0]
        dx, dy = self.serpiente.direccion

        nueva_cabeza = (x + dx, y + dy)

        # Comprobar si consume el alimento
        come = nueva_cabeza == self.alimento.posicion

        if come:
            self.serpiente.aumentar_longitud()

        self.serpiente.mover()

        cabeza = self.serpiente.cuerpo[0]
        x, y = cabeza

        # Colisión con los límites de la pantalla
        if x < 0 or x >= ANCHO or y < 0 or y >= ALTO:
            self.fin_juego = True
            return

        # Colisión con el propio cuerpo
        if cabeza in self.serpiente.cuerpo[1:]:
            self.fin_juego = True
            return

        # Actualización de la puntuación
        if come:
            self.puntuacion += 1
            self.alimento.regenerar(self.serpiente.cuerpo)

            if self.alimento.posicion is None:
                self.fin_juego = True
                self.mensaje = "Has ganado"

    
    # Elementos gráficos del videojuego
    def dibujar(self):
        self.pantalla.fill(NEGRO)

        self.serpiente.dibujar(self.pantalla)
        self.alimento.dibujar(self.pantalla)

        pygame.display.set_caption(
            f"{TITULO} | Puntuación: {self.puntuacion}"
        )

        if self.fin_juego:
            texto = self.fuente.render(
                self.mensaje + " - Presiona R para reiniciar",
                True, BLANCO
            )

            posicion = texto.get_rect(
                center=(ANCHO // 2, ALTO // 2)
            )

            self.pantalla.blit(texto, posicion)

        pygame.display.flip()



    # Bucle principal del videojuego
    def ejecutar(self):

        while self.ejecutando:

            self.eventos()

            if not self.ejecutando:
                break

            self.actualizar()
            self.dibujar()
            self.reloj.tick(VELOCIDAD)

        pygame.quit()
