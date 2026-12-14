# Snake_game1
# 🐍 Juego de la Serpiente en Python (Consola)

Juego clásico de la serpiente desarrollado en Python para ejecutarse en consola. Permite a uno o varios jugadores participar por turnos, sumar puntos comiendo manzanas dentro de un tablero de coordenadas `(10x10)` y consultar al final el historial de partidas y el récord más alto de la sesión.

## 🎮 ¿Cómo jugar?

1. Ejecuta el archivo principal en tu terminal o editor de código (`python serpiente.py`).
2. Ingresa tu **nombre** (el programa valida que el campo no quede vacío) y presiona `[ENTER]` para iniciar.
3. Muévete por el tablero usando las siguientes teclas en mayúscula y presionando `[ENTER]`:
   * **`W`**: Mover hacia arriba (`Y - 1`)
   * **`S`**: Mover hacia abajo (`Y + 1`)
   * **`A`**: Mover hacia la izquierda (`X - 1`)
   * **`D`**: Mover hacia la derecha (`X + 1`)
4. **Objetivo:** Alcanza las coordenadas de la comida para sumar **+10 puntos** por cada manzana.
5. **Fin de la partida:** Pierdes si sales de los límites del tablero (`0` a `10` en `X` o `Y`). Al terminar, puedes decidir si otro jugador desea iniciar una nueva partida (`S/N`).

## Estructuras de Datos Utilizadas

El proyecto implementa las tres estructuras principales de Python para gestionar el historial y los datos de los jugadores:

* **Listas (`ranking`):** Almacena dinámicamente cada partida jugada mediante el método `.append()`, permitiendo guardar los registros de múltiples jugadores en una misma sesión.
* **Diccionarios (`registro_jugador`):** Organiza los datos individuales de cada participante usando claves descriptivas (`"nombre"` y `"puntos"`) antes de guardarlos en la lista general.
* **Tuplas (`record_maximo` y `comida`):** Guarda pares de datos inmutables y fijos, como la posición `(x, y)` de la manzana en el mapa y el récord máximo de la sesión `(nombre, puntos)`.

##  Requisitos e Instalación

* **Lenguaje:** Python 3.x.

##  Ejemplo de Resultados en Consola

Al finalizar todas las partidas, el sistema muestra automáticamente el resumen de la sesión:
====================================
🏆 MEJOR PUNTAJE (Tupla): Carlos con 30 puntos
📋 HISTORIAL DE PARTIDAS (Lista de Diccionarios):
- Jugador: Ana | Puntos: 10
- Jugador: Carlos | Puntos: 30
====================================

