#Mensaje de bienvenida al juego 
print("Bienvenidos al juego de la serpiente")
#con la funcion while vamos hacer un bucle para que ingrese su nombre y si no lo hace no avance
nombre = ""
while nombre == "":
 nombre=input("Escriba su nombre: ")
 if nombre == "":
   print("⚠️ Error: Debes escribir un nombre para continuar.")
print("hola,", nombre +  " bienvenido.")
#Utilizamos un input para que de en empezar al juego
input("Empezar")
#Nuevamente con print vamos a decir que el juego comenzo    
print("el juego de la serpiente a comenzado")
