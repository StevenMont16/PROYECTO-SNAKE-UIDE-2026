
# Proyecto Snake - UIDE 2026
# Autor: Steven Montalvo
# Segunda etapa del desarrollo del videojuego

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
        self.fuente = pygame.font.SysFont("Arial", 26)
        self.fuente_titulo = pygame.font.SysFont("Arial", 55, bold=True)

        self.ejecutando = True
        self.estado = "menu"
        self.puntuacion = 0
        self.record = 0
        self.velocidad = VELOCIDAD
        self.dificultad = "Normal"
        self.mensaje = "Fin del juego"

    # Inicializar o reiniciar una partida
    def reiniciar(self):
        self.serpiente = Serpiente()
        self.alimento = Alimento()
        self.alimento.regenerar(self.serpiente.cuerpo)

        self.puntuacion = 0
        self.estado = "jugando"
        self.mensaje = "Fin del juego"

    # Configurar la dificultad seleccionada
    def seleccionar_dificultad(self, opcion):

        if opcion == 1:
            self.velocidad = 6
            self.dificultad = "Facil"

        elif opcion == 2:
            self.velocidad = 10
            self.dificultad = "Normal"

        else:
            self.velocidad = 16
            self.dificultad = "Dificil"

        self.reiniciar()

    # Control de los eventos del teclado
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

            elif evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_ESCAPE:
                    self.ejecutando = False

                elif self.estado == "menu":

                    if evento.key == pygame.K_1:
                        self.seleccionar_dificultad(1)

                    elif evento.key in (pygame.K_2, pygame.K_RETURN):
                        self.seleccionar_dificultad(2)

                    elif evento.key == pygame.K_3:
                        self.seleccionar_dificultad(3)

                elif self.estado == "jugando":

                    if evento.key == pygame.K_p:
                        self.estado = "pausa"

                    elif evento.key in direcciones and not cambio_realizado:
                        self.serpiente.cambiar_direccion(
                            direcciones[evento.key]
                        )
                        cambio_realizado = True

                elif self.estado == "pausa":

                    if evento.key == pygame.K_p:
                        self.estado = "jugando"

                    elif evento.key == pygame.K_m:
                        self.estado = "menu"

                elif self.estado == "fin":

                    if evento.key == pygame.K_r:
                        self.reiniciar()

                    elif evento.key == pygame.K_m:
                        self.estado = "menu"

    # Actualizar el movimiento y comprobar colisiones
    def actualizar(self):

        if self.estado != "jugando":
            return

        x, y = self.serpiente.cuerpo[0]
        dx, dy = self.serpiente.direccion

        nueva_cabeza = (x + dx, y + dy)

        # Comprobar si la serpiente consume alimento
        come = nueva_cabeza == self.alimento.posicion

        if come:
            self.serpiente.aumentar_longitud()

        self.serpiente.mover()

        cabeza = self.serpiente.cuerpo[0]
        x, y = cabeza

        # Detectar colisiones con las paredes
        if x < 0 or x >= ANCHO or y < 0 or y >= ALTO:
            self.estado = "fin"
            return

        # Detectar colisiones con el propio cuerpo
        if cabeza in self.serpiente.cuerpo[1:]:
            self.estado = "fin"
            return

        # Actualizar puntuacion y record
        if come:
            self.puntuacion += 1

            if self.puntuacion > self.record:
                self.record = self.puntuacion

            self.alimento.regenerar(self.serpiente.cuerpo)

            if self.alimento.posicion is None:
                self.mensaje = "Has ganado"
                self.estado = "fin"

    # Funcion auxiliar para mostrar textos centrados
    def texto(self, contenido, y, color=BLANCO, titulo=False):

        fuente = self.fuente_titulo if titulo else self.fuente
        imagen = fuente.render(contenido, True, color)
        posicion = imagen.get_rect(center=(ANCHO // 2, y))
        self.pantalla.blit(imagen, posicion)

    # Dibujar la cuadricula del tablero
    def dibujar_tablero(self):

        self.pantalla.fill((15, 25, 18))

        for x in range(0, ANCHO, TAMANO_BLOQUE):
            pygame.draw.line(
                self.pantalla, (30, 45, 32),
                (x, 0), (x, ALTO)
            )

        for y in range(0, ALTO, TAMANO_BLOQUE):
            pygame.draw.line(
                self.pantalla, (30, 45, 32),
                (0, y), (ANCHO, y)
            )

    # Mostrar el menu principal
    def dibujar_menu(self):

        self.pantalla.fill((15, 25, 18))

        self.texto("SNAKE", 100, (120, 230, 90), True)
        self.texto("PROYECTO UIDE 2026", 160)

        self.texto("1 - Nivel facil", 230)
        self.texto("2 - Nivel normal", 280)
        self.texto("3 - Nivel dificil", 330)

        self.texto("Flechas: movimiento | P: pausa", 410)
        self.texto("ESC: salir", 450)

        self.texto("Desarrollado por Steven Montalvo", 540)

    # Mostrar los elementos graficos
    def dibujar(self):

        if self.estado == "menu":
            self.dibujar_menu()
            pygame.display.set_caption(TITULO)

        else:
            self.dibujar_tablero()
            self.serpiente.dibujar(self.pantalla)
            self.alimento.dibujar(self.pantalla)

            pygame.display.set_caption(
                f"{TITULO} | Nivel: {self.dificultad} | "
                f"Puntos: {self.puntuacion} | Record: {self.record}"
            )

            if self.estado == "pausa":

                self.pantalla.fill((15, 25, 18))

                self.texto("PAUSA", 180, BLANCO, True)
                self.texto("P - Continuar", 290)
                self.texto("M - Menu principal", 340)

            elif self.estado == "fin":

                self.pantalla.fill((15, 25, 18))

                self.texto(self.mensaje, 150, ROJO, True)
                self.texto(f"Puntuacion: {self.puntuacion}", 240)
                self.texto(f"Record: {self.record}", 280)
                self.texto("R - Reiniciar partida", 370)
                self.texto("M - Menu principal", 420)
                self.texto("ESC - Salir", 470)

        pygame.display.flip()

    # Bucle principal del videojuego
    def ejecutar(self):

        while self.ejecutando:

            self.eventos()

            if not self.ejecutando:
                break

            self.actualizar()
            self.dibujar()

            if self.estado == "jugando":
                self.reloj.tick(self.velocidad)
            else:
                self.reloj.tick(30)

        pygame.quit()
