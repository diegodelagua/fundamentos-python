# Lista de Tareas.

# Lista compuesta por diccionarios con claves y valores
tareas = [
        {"nombre": "Estudiar Python", "completada": False},
        {"nombre": "Entrenar", "completada": True},
        {"nombre": "Darse un baño", "completada": False},
        {"nombre": "Lavar la ropa", "completada": True},
        ]

# Funcion que despliega las tareas guardadas del programa.
def mostrar_tareas():
    if not tareas:
        print("No hay tareas")
    else:
        for i, tarea in enumerate(tareas, 1):
            simbolo = "✓" if tarea["completada"] else "○"
            print(f"{i}. [{simbolo}] {tarea['nombre']}")

while True:
    # Titulo del programa 
    print("---Lista de Tareas---")
    # Opciones a elegir por el usuario
    print("1-Ver todas las tareas.")
    print("2-Agregar una nueva tarea.")
    print("3-Marcar tarea como completada.")
    print("4-Eliminar tarea.")
    print("5-Salir.")

    # Solicita al usuario la instruccion.
    try:
        consulta = int(input("Elige una de las opciones:\n"))
    except ValueError:
        print("Seleccion erronea, vuelve a elegir una de las opciones.")
        continue

    # Evalua la respuesta del usuario.
    match consulta:
        case 1:
            print("Seleccionaste: Ver todas las tareas.")  
            mostrar_tareas()
        case 2:  
            print("Seleccionaste: Agregar una nueva tarea.")
            pide_tarea = input("Dime el nombre de la tarea:\n").capitalize() # Pide el nombre de la nueva tarea.
            nueva_tarea = {"nombre":pide_tarea, "completada": False} # Crea el diccionario.
            tareas.append(nueva_tarea) # Inserta el diccioario en la lista.
            print(f"Agregaste la tarea '{nueva_tarea['nombre']}' a lista.")
            
        case 3:  
            print("Seleccionaste: Marcar tarea como completada.")
            if not tareas:
                print("No hay tareas.")
            else:
                try:
                    consulta_numero = int(input("Escribe el numero de la tarea a marcar:\n")) # Solicita que elija una tarea.
                    if consulta_numero in range(1, len(tareas) + 1):
                        indice = consulta_numero - 1 # Dicta el indice de dicha.
                        tareas[indice]["completada"] = True # Si la tarea estaba en FALSE, la cambia por TRUE.
                        print(f"La tarea '{tareas[indice]['nombre']}' fue marcada como completada.")
                        mostrar_tareas() # Muestra la lista de tareas actualizada.
                    else:
                        print("Numero fuera de rango, intente nuevamente.")
                        continue   
                except ValueError:
                    print("Numero no valido.")
        case 4:  
            print("Seleccionaste: Eliminar Tarea.")
            if not tareas: 
                print("No hay tareas.")
            else:
                mostrar_tareas()
                try:    
                    eliminar = int(input("Que tarea desea eliminar:\n"))
                    if eliminar in range (1, len(tareas) + 1):
                        indice = eliminar - 1
                        nombre_tarea = tareas[indice]['nombre']
                        tareas.pop(indice) # Elimina el diccionario con dicha tarea mediante el metodo POP.
                        print(f"Tarea '{nombre_tarea}' eliminada correctamente.")
                        mostrar_tareas() # Muestra la lista de tareas actualizada.
                    else:
                        print("El numero no esta dentro del rango.")    
                except ValueError:
                    print("Entrada no valida, ingrese un nuevo numero.")
        
        case 5:  
            print("Seleccionaste: Salir.")
            print("Hasta pronto!")
            break
        case _:
            print("Error en la seleccion.")
            continue    
