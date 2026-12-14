print("Bienvenidos al juego de la serpiente") # Mensaje de bienvenida al juego 

# 1. LISTA: Almacenará los diccionarios de cada jugador que juegue una partida
ranking = []

# 2. TUPLA: Guardará el récord histórico de la sesión como (nombre, puntos)
record_maximo = ("Nadie", 0)

# Variable para controlar si quieren jugar otra partida
seguir_jugando = "S"

while seguir_jugando == "S":
    nombre = ""
    # Bucle para que ingrese su nombre y si no lo hace no avance
    while nombre == "": 
        nombre = input("\nEscriba su nombre: ")
        if nombre == "":
            print("⚠️ Error: Debes escribir un nombre para continuar.")

    print("Hola,", nombre + " bienvenido.")
    input("Presiona [ENTER] para Empezar")

    print("El juego de la serpiente ha comenzado")
    print("izquierda=A, derecha=D, arriba=W, abajo=S")

    # Configuramos la posición inicial de la serpiente (tu lógica clásica)
    x = 5
    y = 5
    jugando = True
    puntos = 0

    # 3. TUPLA: Definimos donde se encuentra ubicada la comida (x, y)
    comida = (7, 5)

    # Bucle de la partida actual
    while jugando:
        print("--------------------")
        print("Puntos:", puntos)
        print("Serpiente en: X =", x, "Y =", y)
        print("Comida en:    X =", comida[0], "Y =", comida[1])
        
        direccion = input("Mover (W=arriba, S=abajo, A=izq, D=der): ")
        
        if direccion == "W": 
            y = y - 1 
        elif direccion == "S":
            y = y + 1
        elif direccion == "A":
            x = x - 1
        elif direccion == "D":
            x = x + 1
        else:
            print("Tecla no válida. Usa W, A, S o D.")

        # Verificamos si choca contra la pared
        if x < 0 or x > 10 or y < 0 or y > 10:
            print("¡Chocaste contra la pared,", nombre, "! Perdiste.")
            jugando = False

        # Verificamos si come la manzana (comparando tupla)
        if (x, y) == comida:
            puntos = puntos + 10
            print("¡Ñam! Comiste una manzana. +10 puntos.")

            nueva_x = comida[0] + 3
            nueva_y = comida[1] + 2
            if nueva_x > 10:
                nueva_x = nueva_x - 10
            if nueva_y > 10:
                nueva_y = nueva_y - 10
            comida = (nueva_x, nueva_y)

    print("Fin de la partida,", nombre, ". Puntaje obtenido:", puntos)

    # 4. DICCIONARIO: Creamos el registro completo de esta partida
    registro_jugador = {
        "nombre": nombre,
        "puntos": puntos
    }

    # Guardamos el diccionario dentro de la LISTA 'ranking'
    ranking.append(registro_jugador)

    # Actualizamos la TUPLA del récord si este jugador superó el puntaje máximo
    if puntos > record_maximo[1]:
        record_maximo = (nombre, puntos)
        print("🏆 ¡NUEVO RÉCORD! Superaste el puntaje más alto.")

    seguir_jugando = input("\n¿Desea jugar otro jugador? (S/N): ").upper()

# ==========================================
# RESUMEN FINAL E HISTORIAL DE JUGADORES
# ==========================================
print("\n====================================")
print("🏆 MEJOR PUNTAJE (Tupla):", record_maximo[0], "con", record_maximo[1], "puntos")
print("📋 HISTORIAL DE PARTIDAS (Lista de Diccionarios):")

for partida in ranking:
    print("- Jugador:", partida["nombre"], "| Puntos:", partida["puntos"])
print("====================================")
