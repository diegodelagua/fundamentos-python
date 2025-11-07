# Adivina el numero.
import random

while True:
    # Titulo del programa. 
    print("---Adivina el Numero---")
    print("Selecciona una dificultad...")
    # Opciones a elegir por el usuario.
    print("1 - Facil Rango entre 1-10.")
    print("2 - Rango entre 1-50.")
    print("3 - Rango entre 1-100.")

    try:
        # Solicita al usuario la opcion elegida mediante un numero.
        opcion = int(input("Seleccione la dificultad:\n"))
    except ValueError:
        # Muestra error en caso que el usuario conteste con un valor distinto a las opciones.
        print("Error, debe ingresar una de las opciones.")
        continue

    # Se evalua la opcion seleccionada y comienza el juego. 
    match opcion:
        case 1:
              numero = random.randint(1,10)
              rango_max = 10
              print("Selecciono rango del 1 al 10.")
        case 2:
              numero = random.randint(1,50)
              rango_max = 50
              print("Selecciono rango del 1 al 50.")
        case 3:
              numero = random.randint(1,100)
              rango_max = 100
              print("Selecciono rango del 1 al 100.")
        case _:
              print("Error, debe ingresar una de las opciones.")
              continue

    # Se define un contador que ira incrementando en base a los intentos del usuario.   
    contador = 0

    while True:
        try:
             num_usuario = int(input(f"Elige un numero entre 1 y {rango_max}.\n"))
        except ValueError:
             print("Debe ingresar un numero.")    
             continue
             
        if num_usuario > numero:
            contador += 1
            print(f"El numero {num_usuario} es mayor.")
            continue
        elif num_usuario < numero:
            contador += 1
            print(f"El numero {num_usuario} es menor.")
            continue
        else:
            contador += 1
            print(f"Acertaste el numero era el {numero}.")
            print(f"Lo lograste en {contador} intento/s. Felicitaciones!")

        # Bucle para consultar al usuario si desea seguir con el programa o no.     
        while True:
            pregunta = input("¿Quieres volver a jugar? (si/no):\n").lower()
            if pregunta == "si":
                    break  # Se reinicia el juego.
            elif pregunta == "no":
                    print("Gracias por jugar. ¡Hasta luego!")
                    exit()
            else:
                    print("Respuesta erronea. Por favor, escriba 'si' o 'no'")

        break
                     
        
        