# Conversor de temperatura.

# Comienzo del programa mediante un bucle .
while True: 
    # Titulo del programa.
    print("---Conversor de Temperatura---\n")
    print("Elija una opcion:")
    # Opciones a elegir por el usuario.
    print("1-Celsius → Fahrenheit.")
    print("2-Celsius → Kelvin.")
    print("3-Fahrenheit → Celsius.")
    print("4-Fahrenheit → Kelvin.")
    print("5-Kelvin → Celsius.")
    print("6-Kelvin → Fahrenheit.")
    print("7-Salir.")

    
    try:
        # Solicita al usuario la opcion elegida mediante un numero.
        opcion = int(input("Ingrese una de las opciones:\n"))
    except ValueError:
            # Muestra un mensaje de error en caso de que el usuario ingrese algo que no sea un numero.
            print("❌ Debe ingresar un número.")
            continue
    
    # Se evalua la opcion seleccionada y realiza el calculo.
    match opcion:
            case 1: 
                print("Selecciono convertir de Celsius a Fahrenheit.")
                valor = float(input("Ingrese un valor de temperatura a transformar:\n"))
                resultado = round(((valor * 9/5) + 32),2)
                print(f"{valor}°C equivalen a {resultado}°F.\n")
            case 2: 
                print("Selecciono convertir de Celsius a Kelvin.")
                valor = float(input("Ingrese un valor de temperatura a transformar:\n"))
                resultado = round((valor + 273.15),2)
                print(f"{valor}°C equivalen a {resultado}K.\n")
            case 3: 
                print("Selecciono convertir de Fahrenheit a Celsius.")
                valor = float(input("Ingrese un valor de temperatura a transformar:\n"))
                resultado = round(((valor - 32) * 5/9),2)
                print(f"{valor}°F equivalen a {resultado}°C.\n")
            case 4: 
                print("Selecciono convertir de Fahrenheit a Kelvin.")
                valor = float(input("Ingrese un valor de temperatura a transformar:\n"))
                resultado = round(((valor - 32) * 5/9 +273.15),2)
                print(f"{valor}°F equivalen a {resultado}K.\n")
            case 5: 
                print("Selecciono convertir de Kelvin a Celsius.")
                valor = float(input("Ingrese un valor de temperatura a transformar:\n"))
                if valor < 0:
                     print("Kelvin no puede ser negativo.\n")
                     continue
                resultado = round((valor - 273.15),2)
                print(f"{valor}K equivalen a {resultado}°C.\n")
            case 6: 
                print("Selecciono convertir de Kelvin a Fahrenheit.")
                valor = float(input("Ingrese un valor de temperatura a transformar:\n"))
                if valor < 0:
                     print("Kelvin no puede ser negativo.\n")
                     continue
                resultado = round(((valor - 273.15) * 9/5 + 32),2)
                print(f"{valor}K equivalen a {resultado}°F.\n")
            case 7: 
                print('Selecciono "Salir". ¡Hasta luego!')
                break
            case _:
                print("Seleccion erronea. Vuelva a intentar.")
                continue
    
    # Bucle para consultar al usuario si desea seguir con el programa o no.
    while True:
        pregunta = input("¿Quiere realizar otra conversión? (si/no):\n").lower()
        
        if pregunta == "si":
            break  # Vuelve al menú principal
        elif pregunta == "no":
            print("Gracias por usar el conversor. ¡Hasta luego!")
            exit()
        else:
            print("Respuesta erronea. Por favor, escriba 'si' o 'no'.")