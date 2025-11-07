# Conversor de divisas.

valor_ars = 1
valor_usd = 1400 * valor_ars
valor_eur = 1500 * valor_ars

while True:
    # Titulo del programa. 
    print("---Conversor de Divisas---")
    # Opciones a elegir por el usuario.
    print("1 - ARS -> USD")
    print("2 - ARS -> EUR")
    print("3 - USD -> EUR")
    print("4 - USD -> ARS")
    print("5 - EUR -> USD")
    print("6 - EUR -> ARS")
    print("7 - Salir.")

    try:
        # Solicita al usuario la opcion elegida mediante un numero.
        opcion = int(input("Elige un numero opcion:\n"))
    except ValueError:
        print("Seleccion erronea,vuelve a intentarlo.")
        continue

    # Si la opcion es 7 se cierra el programa.
    if opcion == 7:
        print("Saliendo del conversor...")
        break
    
    # La respuesta del usuario tiene que estar entre un rango del 1 al 7, sino da error.
    if opcion not in range(1, 7):
        print("Opción no válida. Intente nuevamente.")
        continue

    # Pide al usuario que ingrese un numero.
    try:
        monto = float(input("Ingrese un monto:\n"))
    except ValueError:
        print("Debe ingresar un monto en numeros, vuelva a intentarlo.")
        continue
    
    # Evalua la respuesta del usuario y calcula.
    match opcion:
            case 1:
                print ("Convertir de ARS a USD")
                resultado = round(monto / (valor_usd),2)
                print(f"{monto} ARS equivalen a {resultado} USD")

            case 2:
                print ("Convertir de ARS a EUR")
                resultado = round(monto / (valor_eur),2)
                print(f"{monto} ARS equivalen a {resultado} EUR")
            case 3:
                print ("Convertir de USD a EUR")
                resultado = round((monto * valor_usd )/ (valor_eur),2)
                print(f"{monto} USD equivalen a {resultado} EUR")
            case 4:
                print ("Convertir de USD a ARG")
                resultado = round(monto * (valor_usd),2)
                print(f"{monto} USD equivalen a {resultado} ARS")
            case 5:
                print ("Convertir de EUR a USD")
                resultado = round((monto * valor_eur )/ (valor_usd),2)
                print(f"{monto} EUR equivalen a {resultado} USD")
            case 6:
                print ("Convertir de EUR a ARS")
                resultado = round(monto * (valor_eur),2)
                print(f"{monto} EUR equivalen a {resultado} ARS")
            case _:
              print(f"{opcion} no es una opcion, vuelva a intentarlo.")
