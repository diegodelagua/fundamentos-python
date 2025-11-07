# Generador de contraseñas

import string
import random

# Funcion que valida la respuesta del usuario a las condiciones propuestas por el programa.
def validar (mensaje):
    while True:
        respuesta = input(mensaje).lower()
        if respuesta == "si":
            return True
        elif respuesta == "no":
            return False
        else:
            print("Error en la respuesta. Por favor, escribe 'si' o 'no'.")

# Comienzo del programa.
while True:
    # Titulo del programa 
    print("---Generador de Contraseñas---")

    try:
        # Solicita valor al usuario
        consulta = int(input("De cuantos caracteres quieres tu contraseña(entre 6 y 20 caracteres)?\n"))
        if consulta < 6 or consulta > 20:
            print("El numero debe estar entre 6 y 20.")
            continue
        print(f"Elegiste {consulta} caracteres.")
    except ValueError:
        print("Error al responder la pregunta")
        continue
    
    
    while True:
        # Analiza las respuestas del usuario y las guarda en variables.
        mayus = validar("Quieres incluir letras mayusculas?\n")
        minus = validar("Quieres incluir letras minusculas?\n")
        numeros = validar("Quieres incluir numeros?\n")
        simbolos =validar("Quieres incluir simbolos (!@#$%&*)?\n")

        # Se declara un string vacio y se completara en base a las respuestas del usuario
        cadena = ""

        # Completan el string con todos los caracteres posibles
        if mayus:
            cadena += string.ascii_uppercase # Inserta todas las letras en mayuscula.
        
        if minus:
            cadena += string.ascii_lowercase # Inserta todas las letras en minuscula.
    
        if numeros:
            cadena += string.digits # Inserta todos los digitos (0 al 9)
    
        if simbolos:
            cadena += string.punctuation # Inserta todos los simbolos disponibles
        
        # Si todas las respuestas fueron negativas, la cadena no se completa con ningun valor,por lo tanto vuelve a realizar las preguntas. 
        if cadena == "": 
            print("Debes elegir al menos una opcion.")
            continue


        contrasena = ""

        for i in range(consulta):
            letra = random.choice(cadena)
            contrasena += letra

        print(f"Tu contraseña es {contrasena}")
    
        
        while True:   
            pregunta = input("¿Quieres volver a generar una contraseña? (si/no):\n").   lower()
            if pregunta == "si":
                        break  # Se reinicia el juego
            elif pregunta == "no":
                        print("Gracias por usar el programa. ¡Hasta luego!")
                        exit()
            else:
                print("Respuesta erronea. Por favor, escriba 'si' o 'no'")
        break
       
          