# Contador de palabras.

while True:
    # Titulo del programa .
    print("---Contador de Palabras---")

    # Pide al usuario texto, o palabras para analizar.
    texto = input("Introduce un texto...\n").lower()
    if not texto or texto.isspace(): # ISSPACE detecta solo espacios.
        print("No puedes ingresar un texto vacio.\n")
        continue

    palabras = texto.split() # SPLIT incluye todas las palabras en una lista.

    espacios = texto.replace(" ","") # REPLACE elimina los espacios.
   
    print("---Estadisticas---")
    cantidad_palabras = len(palabras) # LEN cuenta los elementos de la lista.
    print(f"Palabras: {cantidad_palabras}.")
    caracteres_sin_espacio = len(espacios) # Cuenta las letras sin espacio.
    print(f"Caracteres sin espacio: {caracteres_sin_espacio}.")
    caracteres_con_espacio = len(texto) # Cuenta las letras con espacio.
    print(f"Caracteres con espacio: {caracteres_con_espacio}.")
    punto = texto.count(".") # Cuenta la cantidad de puntos .
    exclamacion = texto.count("!") # Cuenta la cantidad de !
    pregunta = texto.count("?") # Cuenta la cantidad de ?
    oraciones = punto + exclamacion + pregunta # Muestra el numero de oraciones (APROX).
    print(f"Oraciones : {oraciones}.")
    palabra_mas_larga = max(palabras, key=len)
    print(f"Palabra mas Larga: {palabra_mas_larga}")

    # Bucle para consultar al usuario si desea seguir con el programa o no.
    while True:
        final = input("¿Quieres reiniciar el programa? (si/no):\n").lower()

        if final == "si":
            break  
        elif final == "no":
            print("Gracias por usar el programa. ¡Hasta luego!")
            exit()
        else:
            print("Respuesta erronea. Por favor, escriba 'si' o 'no'.")
    continue
