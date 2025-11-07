# Calculadora de IMC.

# Titulo del programa. 
print ("---Calculadora de IMC---")

# Se define funcion calculadora.
def imc(peso, altura):
    return peso / (altura **2)

#Se inicia el programa.
while True:
        try:
            # Solicita al usuario que ingrese un numero.
            peso = float(input("Ingrese el valor de su peso corporal:\n"))
            if peso <= 0:
                 print("El peso debe ser mayor a 0.")
                 continue
        except ValueError:
            # Muestra un mensaje de error en caso de que el usuario ingrese algo que no sea un numero.
            print("❌ Debe ingresar un numero.")
            continue

        try:
            # Solicita al usuario que ingrese un numero.
            altura = float(input("Ingrese un valor de altura corporal en mts, ej: 1.75\n"))
            if altura <= 0:
                 print("La altura debe ser mayor a 0.")
                 continue
        except ValueError:
            # Muestra un mensaje de error en caso de que el usuario ingrese algo que no sea un numero.
            print("❌ Debe ingresar un numero.")
            continue

        # Se guarda en una variable el calculo de los valores obtenidos  .  
        resultado = round(imc(peso,altura),2)
        # Se evaluan las condiciones del valor final.
        if resultado < 18.5:
             print(f"Su IMC es de {resultado}\nSe encuentra bajo de peso.\n")
        elif resultado <= 24.9:
             print(f"Su IMC es de {resultado}\nSu peso es normal.\n")
        elif resultado <= 29.9:
             print(f"Su IMC es de {resultado}\nUsted tiene sobrepeso.\n")
        else:
            print (f"Su IMC es de {resultado}\nUsted tiene obesidad.\n")
        
        # Bucle para consultar al usuario si desea seguir con el programa o no.
        while True:
            pregunta = input("¿Quiere realizar otra consulta? (si/no):\n").lower()
            if pregunta == "si":
                break  # Vuelve al menú principal.
            elif pregunta == "no":
                print("Gracias por usar la calculadora. ¡Hasta luego!")
                exit()
            else:
                print("Respuesta erronea. Por favor, escriba 'si' o 'no'.")  
