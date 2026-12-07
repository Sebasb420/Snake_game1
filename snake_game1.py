print("Bienvenidos al juego de la serpiente") #Mensaje dsebase bienvenida al juego 
nombre = ""
#con la funcion while vamos hacer un bucle para que ingrese su nombre y si no lo hace no avance
while nombre == "": 
 nombre=input("Escriba su nombre: ")
 if nombre == "":
   print("⚠️ Error: Debes escribir un nombre para continuar.")
print("hola,", nombre +  " bienvenido.")
#Utilizamos un input para que de en empezar al juego
input("Preciona [ENTER] para Empezar")
#Nuevamente con print vamos a decir que el juego comenzo    
print("el juego de la serpiente a comenzado")
print("izquierda=A, derecha=D,arriba=W, abajo=S")
# conjuguramos la posicion inicial de la serpiente
x=5
y=5
jugando=True
#definimos donde se encuentra ubicada la comida
comida_x=7
comida_y=5
#definimos que inicia con puntaje cero
puntos=0
#aqui ralizamos un bucle para la entrada de la dirrecion de la serpiente
while jugando:
  print("--------------------") #serpiente
  print("puntos:",puntos) #impresion de puntaje
  print("serpiente en: X=", x,"Y =", y) #imprimimos la ubicacion de la serpiente
  print("Comida en:    X =", comida_x, "Y =", comida_y) #impimimos la ubicacion de donde esta la comida
  direccion=input("Mover (W=arriba, S=abajo, A=izq, D=der): ") #definimos la variable direccion que es la que dara movimiento
# aqui vamos a condicionar la direccion 
  if direccion == "W": 
    y= y - 1 
  elif direccion == "S":
    y = y + 1
  elif direccion == "A":
    x = x - 1
  elif direccion == "D":
    x = x + 1
  else: #si la condicion es falsa imprima =
    print("Tecla no válida. Usa W, A, S o D.") #si se aplasta una tecla diferente salga tecla no valida

  # CON ESTA FUNCION DEFINIMOS SI SE PASA DE 10 QUE ES EL LIMITE PIERDA 
  if x < 0 or x > 10 or y < 0 or y > 10:
    print("¡Chocaste contra la pared,", nombre, "! Perdiste.")
    jugando = False

  # ESTA FUNCION IF UTILIZAMOS PARA QUE SI LA SERPIENTE COMA APAREZCA QUE COMIO y GANE 10 PUNTOS
  if x == comida_x and y == comida_y:
   puntos = puntos + 10
   print("¡Ñam! Comiste una manzana. +10 puntos.")

# CON ESTO VAMOS A CAMBIAR DE POSICION LA COMIDA DE LA SERPIENTE
   comida_x = comida_x + 3
   comida_y = comida_y + 2

 # ESTA FUNCION UTULIZAMOS PARA QUE LA COMIDA QUEDE DENTRO DEL TABLERO
  if comida_x > 10:
      comida_x = comida_x - 10
  if comida_y > 10:
      comida_y = comida_y - 10
print("Fin del juego,", nombre, ". Puntaje final:", puntos) #AQUI YA NOS INDICA EL FIN DEL JUEGO CON EL PUNTAJE 