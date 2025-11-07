# Calculadora Simple.

# Esta calculadora solicita al usuario una operacion a elegir y posteriormente dos numeros a evaluar.

# Defino las funciones de los calculos.

def sumar(numero1,numero2):
    return numero1 + numero2

def restar(numero1,numero2):
    return numero1 - numero2

def multiplicacion(numero1,numero2):
    return numero1 * numero2

def division(numero1,numero2):
    if numero2 == 0: # Condicional que anula la division por 0.
        return print("No se puede dividir por 0.")
    else:
        return numero1 /numero2

def resto(numero1,numero2):
    return numero1 % numero2

def exponente(numero1,numero2):
    return numero1 ** numero2

# Inicio al bucle.
while True:
    # Titulo del programa. 
    print("---Calculadora---\n")
    print("Elija una opcion de la lista:")
    # Opciones a elegir por el usuario.
    print("-1: Sumar.")
    print("-2: Restar.")
    print("-3: Multiplicacion.")
    print("-4: Division.")
    print("-5: Resto.")
    print("-6: Exponente.")
    print("-7: Salir.")

    # Solicita al usuario la instruccion.
    opcion = int(input("Seleccione una de las opciones listadas:\n"))

    # Se evalua la opcion seleccionada.
    match opcion:
        case 1:
            print('Ha seleccionado "Sumar"')
        case 2:
            print('Ha seleccionado "Restar"')
        case 3:
            print('Ha seleccionado "Multiplicar"')
        case 4:
            print('Ha seleccionado "Division"')
        case 5:
            print('Ha seleccionado "Resto"')
        case 6:
            print('Ha seleccionado "Exponente"')
        case 7:
            print('Ha seleccionado "Salir"')
            break
        case _:
            print("La seleccion es erronea.")
            continue

    # Solicita operandos al usuario
    numero1 = float(input("Ingrese el primer valor: "))    
    numero2 = float(input("Ingrese el segundo valor: "))    

    # Evalua y calcula en base a la opcion seleccionada
    match opcion:
            case 1: 
                opcion = round(sumar(numero1,numero2),2)
                print(f"El resultado de sumar {numero1} y {numero2} es: {opcion}\n")
            case 2: 
                opcion = round(restar(numero1,numero2),2)
                print(f"El resultado de restar {numero1} y {numero2} es: {opcion}\n")
            case 3: 
                opcion = round(multiplicacion(numero1,numero2),2)
                print(f"El resultado de multiplicar {numero1} y {numero2} es: {opcion}\n")
            case 4: 
                opcion = division(numero1, numero2)
                if isinstance(opcion, (int, float)):
                    opcion = round(opcion, 2)
                    print(f"El resultado de dividir {numero1} entre {numero2} es: {opcion}\n")
            case 5: 
                opcion = round(resto(numero1,numero2),2)
                print(f"El resultado del resto de {numero1} y {numero2} es: {opcion}\n")
            case 6: 
                opcion = round(exponente(numero1,numero2),2)
                print(f"El resultado de {numero1} elevado a {numero2} es: {opcion}\n")
                