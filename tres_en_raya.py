#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tres en Raya (Tic‑Tac‑Toe) con excepciones
Plantilla única para entregar como un solo archivo.
El estudiante debe completar o corregir cada sección marcada con
# TODO o # FIXME.
"""

# ── Datos del estudiante ─────────────────────────────────────────────────────
# Completado: Datos del estudiante
ESTUDIANTE_NOMBRE = "Campo Vivero, Diego Alfonso"   # Completado: Apellido(s), Nombre(s)
ESTUDIANTE_GRUPO  = "213023_81"   # Completado: grupo

print(f"Estudiante: {ESTUDIANTE_NOMBRE} — Grupo: {ESTUDIANTE_GRUPO}")

# ── Clase de excepción ───────────────────────────────────────────────────────
class JuegoTerminacion(Exception):
    """Excepción para indicar que el juego debe terminar."""
    pass

# ── Función para imprimir el tablero ─────────────────────────────────────────
def imprimir_tablero(tablero): 
    """Imprime el tablero de 3×3."""
    # Recorre las 9 celdas e imprime cada fila con ' | ' y separadores '---------'
    for i in range(3):
        fila = tablero[3*i : 3*i+3]
        print(" | ".join(fila))
        if i < 2:
            print("---------")
    print()

# ── Comprobar victoria y empate ──────────────────────────────────────────────
def comprobar_victoria(tablero, jugador):
    """Devuelve True si el jugador ha conseguido tres en raya."""
    combos = [
        (0,1,2), (3,4,5), (6,7,8),   # filas
        (0,3,6), (1,4,7), (2,5,8),   # columnas
        (0,4,8), (2,4,6)             # diagonales
    ]
    # Expresión lógica corregida para detectar correctamente cualquiera de los combos
    return any(all(tablero[pos] == jugador for pos in combo) for combo in combos)

def tablero_lleno(tablero):
    """True si no quedan espacios vacíos."""
    # Función que devuelve True cuando no hay ' ' en tablero
    return ' ' not in tablero

# ── Pedir movimiento al jugador ─────────────────────────────────────────────
def pedir_movimiento(tablero, jugador):
    """
    Pide al jugador una posición del 1 al 9 y valida la elección.
    Controla ValueError y KeyboardInterrupt.
    """
    while True:
        try:
            entrada = input(f"Jugador {jugador}, elija casilla (1-9): ")
            # Si escribe 'salir' o 'exit', lanza JuegoTerminacion
            if entrada.lower() in ['salir', 'exit']:
                raise JuegoTerminacion("Partida cancelada por el usuario")
            
            pos = int(entrada) - 1
            # Valida que pos esté en 0–8 y que tablero[pos] == ' '
            if pos < 0 or pos > 8:
                print("Número fuera de rango. Ingrese un número del 1 al 9.")
                continue
            
            if tablero[pos] != ' ':
                print("Esa casilla ya está ocupada. Elija otra.")
                continue
            
            # Si todo es válido, devuelve pos
            return pos
            
        except ValueError:
            print("Entrada inválida. Ingrese un número del 1 al 9 o 'salir'.")
        except KeyboardInterrupt:
            # Valida Ctrl+C lanzando JuegoTerminacion
            raise JuegoTerminacion("Partida cancelada por el usuario (Ctrl+C)")

# ── Lógica de una partida ───────────────────────────────────────────────────
def partida():
    """Ejecuta una partida completa del juego."""
    tablero = [" "] * 9
    turno = "X"
    # Imprime el tablero inicial
    print("Tablero inicial:")
    imprimir_tablero(tablero)
    
    try:
        while True:
            # Valida movimiento y actualiza tablero
            pos = pedir_movimiento(tablero, turno)
            tablero[pos] = turno
            
            # Imprime tablero
            imprimir_tablero(tablero)
            
            # Comprueba victoria y empate
            if comprobar_victoria(tablero, turno):
                print(f"¡Jugador {turno} ha ganado!")
                break
            
            if tablero_lleno(tablero):
                print("¡Empate! El tablero está lleno.")
                break
            
            # Cambia turno entre 'X' y 'O'
            turno = 'O' if turno == 'X' else 'X'
            
    except JuegoTerminacion:
        # Mensaje de partida cancelada
        print("Partida cancelada por el usuario.")

# ── Función principal ───────────────────────────────────────────────────────
def main():
    """Función principal del programa."""
    # Mensaje de bienvenida indicando que se puede escribir 'salir'
    print("¡Bienvenido al juego Tres en Raya!")
    print("Para salir del juego en cualquier momento, escriba 'salir' o presione Ctrl+C")
    print()
    
    try:
        while True:
            partida()
            # Pregunta "¿Jugar otra partida? (s/n)" y controla la respuesta
            while True:
                try:
                    respuesta = input("¿Jugar otra partida? (s/n): ").lower().strip()
                    if respuesta in ['salir', 'exit']:
                        raise JuegoTerminacion("Fin del programa por petición del usuario")
                    if respuesta in ['s', 'si', 'sí', 'y', 'yes']:
                        print("\n" + "="*40)
                        print("¡Nueva partida!")
                        print("="*40 + "\n")
                        break
                    elif respuesta in ['n', 'no']:
                        raise JuegoTerminacion("Fin del programa por petición del usuario")
                    else:
                        print("Por favor responda 's' para sí o 'n' para no.")
                except KeyboardInterrupt:
                    raise JuegoTerminacion("Fin del programa por petición del usuario (Ctrl+C)")
                    
    except JuegoTerminacion:
        # Mensaje de finalización por petición del usuario
        print("Finalizando el juego por petición del usuario.")
    except Exception as e:
        # Imprime un mensaje de error inesperado usando e
        print(f"Error inesperado: {e}")
    finally:
        # Mensaje final de cierre
        print("Programa terminado. ¡Gracias por jugar!")

if __name__ == "__main__":
    main()