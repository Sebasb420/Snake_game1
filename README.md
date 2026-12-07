# Snake_game1
Avance juego de la serpiente UIDE
En esta ocacion realice el juego de la serpiente 
1. Registro e inicio: Primero pide el nombre del jugador mediante un ciclo (Loop) que impide avanzar si el campo queda vacío. Una vez ingresado, lo saluda y espera confirmación para iniciar la partida.
2. Preparación del tablero: Inicializa las variables del juego: coloca a la serpiente en el centro (x = 5, y = 5), ubica la primera comida (comida_x = 7, comida_y = 5), pone los puntos en 0 y activa el estado jugando = 1.
3. Ciclo principal del juego: Mientras jugando no sea 0, el programa muestra las coordenadas actuales, lee la dirección (W, A, S, D) y actualiza la posición de la serpiente mediante condicionales anidados (Selection). En cada turno revisa dos eventos:
	• Colisión: Si las coordenadas salen del rango 0 a 10, muestra el mensaje de derrota y cambia jugando a 0 para terminar el ciclo.
	• Alimentación: Si las coordenadas de la serpiente coinciden con las de la comida, suma 10 puntos y reubica la comida dentro de los límites del tablero.
la codificación se la realizo en python y el diagrama en raptor
