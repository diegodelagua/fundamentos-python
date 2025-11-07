# Agenda de contactos.

# Lista con diccionarios de contactos.
agenda = [
    {
        "nombre": "Juan Perez",
        "telefono": "3512345678",
        "e-mail": "juan.perez@example.com"
    },
    {
        "nombre": "Maria Gomez",
        "telefono": "1122334455",
        "e-mail": "maria.gomez@example.com"
    },
    {
        "nombre": "Carlos Lopez",
        "telefono": "2495566778",
        "e-mail": "carlos.lopez@example.com"
    },
    {
        "nombre": "Lucia Fernandez",
        "telefono": "3879988776",
        "e-mail": "lucia.fernandez@example.com"
    },
    {
        "nombre": "Sofia Ramirez",
        "telefono": "1165543322",
        "e-mail": "sofia.ramirez@example.com"
    }
]

# Funcion para mostrar la informacion en los diccionarios.
def mostrar_contacto():
     for i, contacto in enumerate (agenda,1):
                        print(f"-{i}. {contacto['nombre'].capitalize()}")
                        print(f"-Tel: {contacto['telefono']}")
                        print(f"-E-mail: {contacto['e-mail']}\n")

while True:
    # Titulo del programa .
    print("---Agenda de Contactos---")
    print("Menu de Opciones.")
    # Opciones a elegir por el usuario.
    print("1-Ver todos los contactos.")
    print("2-Agregar nuevo contacto.")
    print("3-Buscar Contacto.")
    print("4-Eliminar Contacto.")
    print("5-Editar Contacto.")
    print("6-Salir.\n")    
    
    try:
        # Solicita al usuario la opcion elegida mediante un numero.
        opcion = int(input("Elija una opcion:\n"))
    except ValueError:
        print("Seleccion erronea, vuelve a intentarlo.")
        continue
    
    # Evalua la opcion seleccionada por el usuario.
    match opcion:
            case 1:
                print("---CONTACTOS---")
                if not agenda:
                    print("No hay contactos en la agenda.")
                else:
                    mostrar_contacto()
                        
            case 2:
                # Pide datos al usuario y los guarda en variables.
                nuevo_nombre = input("Nombre del nuevo contacto:\n")
                nuevo_numero = input("Numero:\n")
                nuevo_mail = input("E-mail:\n")
                nuevo_contacto = { # Crea el diccionario con los nuevos datos.
                        "nombre": nuevo_nombre,
                        "telefono": nuevo_numero,
                        "e-mail" : nuevo_mail,
                        }
                agenda.append(nuevo_contacto) # Con APPEND lo agrega al final de la lista.
                print(f"Contacto {nuevo_nombre} agregado.")
            case 3:
                busqueda = input ("Buscar contacto:\n").lower()
                encontrado = False # Inicia la condicion en FALSE y en caso de encontrar similud el FOR lo pasa a TRUE y lo muestra.
                for contacto in agenda:
                    if busqueda in contacto["nombre"].lower():
                        print(f"- {contacto['nombre']}")
                        print(f"  Tel: {contacto['telefono']}")
                        print(f"  E-mail: {contacto['e-mail']}\n")
                        encontrado = True
                if not encontrado: # Si no lo encuentra, imprime el mensaje.
                        print("No se encontro el contacto.")
              
            case 4:
                print("---CONTACTOS---")
                for i, contacto in enumerate (agenda,1):
                        print(f"-{i}. {contacto['nombre']}")
                try:        
                    consulta = int(input("Que usuario desea eliminar:\n"))
                    if consulta in range (1,len(agenda) + 1):
                        indice = consulta -1
                        nombre_eliminado = agenda[indice]['nombre'] # Guarda el nombre del contacto antes de borrarlo.
                        agenda.pop(indice) # Lo elimina con el metodo POP.
                        print(f"Se elimino el contacto {nombre_eliminado}")
                    else:
                        print("Usuario no encontrado.")
                except ValueError:
                  print("Error, debe ingresar un numero de contacto.")
                      
            case 5:
                print("---CONTACTOS---")
                mostrar_contacto()
                consulta = int(input("Que usuario desea editar:\n"))
                if consulta in range (1,len(agenda) + 1):
                        indice = consulta -1
                        # Consulta al usuario que claves quiere editar.
                        nuevo_nombre = input("Ingrese el nuevo nombre (enter para no cambiar):\n")
                        nuevo_numero = input("Ingrese el nuevo numero (enter para no cambiar):\n")
                        nuevo_mail = input("Ingrese el nuevo E-mail (enter para no cambiar):\n")
                        # En caso de introducir nuevos valores procede a editarlos.
                        if nuevo_nombre:
                             agenda[indice]['nombre'] = nuevo_nombre
                        else:
                             agenda[indice]['nombre']
                        if nuevo_numero:
                             agenda[indice]['telefono'] = nuevo_numero
                        else:
                             agenda[indice]['telefono']
                        if nuevo_mail:
                             agenda[indice]['e-mail'] = nuevo_mail
                        else:
                             agenda[indice]['e-mail']
                        print("Usuario modificado.")
                else:
                        print("Usuario no encontrado.")

            case 6:
                print("Gracias por usar el sistema. Hasta pronto!")
                break
              
            case _: 
                print("Error en la seleccion.")