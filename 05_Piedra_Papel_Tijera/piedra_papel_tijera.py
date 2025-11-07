# Piedra, Papel o Tijera.
import random

reglas = {
    "piedra" : "tijera",
    "papel" : "piedra",
    "tijera" : "papel",
}

while True:
    # Titulo del programa. 
    print("---¨Piedra, Papel o Tijera---")
    print("Elije:")
    # Opciones a elegir por el usuario.
    print("-Piedra.")
    print("-Papel.")
    print("-Tijera.")
    
    # Lista con elementos del juego.
    elementos = ["piedra","papel","tijera"]
    # Genera un indice aleatorio correspondiente a la lista y y lo guarda.
    aleatorio = random.choice(elementos)
    
    # Solicita al usuario la opcion elegida mediante un numero.
    usuario = input("Dime tu eleccion:\n").lower()
   
   # Analiza la seleccion del usuario
    match usuario:
        case "piedra":
            print("Elegiste Piedra.")
        case "papel":
            print("Elegiste Papel.")
        case "tijera":
            print("Elegiste Tijera.")
        case _:
            print("Error en la seleccion, por favor vuelve a intentarlo.")
            continue
    
    # Comienza a evaluar las condiciones y da un resultado final.
    if usuario == aleatorio:
        print(f"La maquina eligio {aleatorio}, Empate!")
    elif reglas[usuario] == aleatorio:
        print(f"La maquina eligio {aleatorio} ¡Ganaste! 🎉")
    else:
        print(f"La maquina eligio {aleatorio} Perdiste 😢")
        
    while True:
                pregunta = input("Quieres volver a jugar? (si/no):\n").lower()

                if pregunta == "si":
                        break  # Se reinicia el juego
                elif pregunta == "no":
                        print("Gracias por jugar. ¡Hasta luego!")
                        exit()
                else:
                        print("Respuesta erronea. Por favor, escriba 'si' o 'no'.")




        
        





        



