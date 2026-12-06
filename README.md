# PROYECTO SNAKE - UIDE 2026

## Información general

- Autor: Steven Montalvo
- Universidad: Universidad Internacional del Ecuador (UIDE)
- Carrera: Ingenieria en Ciberseguridad
- Materia: Lógica de Programación
- Proyecto: Snake - Juego de la serpiente

## Descripción del proyecto

En este proyecto de l juego de la serpiente, se desarrolla mediante el programa de Python y la libreria de Pygame, aplicando los conocimientos adquiridos.

## Objetivo

Desarrollar un videojuego funcional mediante la implementación de estructuras de control, funciones, clases y módulos independientes.

## Herramientas utilizadas

- Python 3.13
- Pygame 2.6.1
- Visual Studio Code
- Git
- GitHub

## Funcionalidades implementadas

- Menu principal del videojuego.
- Tres niveles de dificultad.
- Movimiento de la serpiente.
- Generacion aleatoria de alimentos.
- Crecimiento de la serpiente.
- Sistema de puntuacion.
- Record de puntuacion durante la sesion.
- Deteccion de colisiones.
- Pausa y continuacion de la partida.
- Reinicio de la partida.
- Retorno al menu principal.
- Interfaz grafica con cuadricula.

## Arquitectura del software

El proyecto se encuentra dividido en cinco módulos:

- main.py: inicio del programa.
- juego.py: control general del videojuego.
- serpiente.py: movimiento y crecimiento.
- alimento.py: generación de alimentos.
- configuracion.py: parámetros generales del videojuego.

## Instalación

```bash
py -3.13 -m pip install -r requirements.txt
```

## Ejecución

```bash
py -3.13 src/main.py
```

## Controles

- 1: Dificultad facil.
- 2: Dificultad normal.
- 3: Dificultad dificil.
- Flechas del teclado: movimiento.
- P: Pausar y continuar.
- R: Reiniciar la partida.
- M: Regresar al menu desde la pausa o fin de partida.
- ESC: Salir del videojuego.

## Estado del proyecto

Primera etapa de desarrollo: configuración del entorno, codificación inicial, pruebas de funcionamiento y corrección de errores.

Segunda etapa: Se creo unas funciones donde los jugadores puedan elegir la dificultad, se mejoro el menu y los colores del videojuego.
