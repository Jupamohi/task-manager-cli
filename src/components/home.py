import json
import sys

# variables globales
global index
ruta = "src/database/task.json"

# Cargar las tareas existentes desde el archivo JSON
try:
    with open(ruta, 'r') as datos:
        tareas = json.load(datos)
        index = len(tareas)

except FileNotFoundError:
    print("File not found. Please check the file path and try again.")
    sys.exit(1)

# Función para agregar tareas
def agregar_tareas():
    global index
    index += 1
    tareas[index] = {
        "titulo": input("Ingrese el título de la tarea: "),
        "descripcion": input("Ingrese la descripción de la tarea, estos es opcional, asi que puede dejarlo vacio: "),
        "estado": 0 } # 0 para pendiente, 1 para completada}

    with open(ruta, 'w') as datos:
        json.dump(tareas, datos, indent=4)

# Funcion para listar las tareas
def listar_tareas():
    for id in tareas:
        print( "ID:", id, "-","Titulo: ",tareas[id]["titulo"], "-","Descripcion", tareas[id]["descripcion"], "-","Estado: ", "Completada" if tareas[id]["estado"] == 1 else "Pendiente")

# Función para eliminar tareas
def eliminar_tareas():
    id = input("Ingrese el ID de la tarea que desea eliminar: ")
    del tareas[id]
    with open(ruta, 'w') as datos:
        json.dump(tareas, datos, indent=4)


print("1. Agregar tarea")
print("2. Listar tareas")
print("3. Eliminar tarea")
indx = int(input("Elije que quieres hacer: "))

match indx:
    case 1:
        agregar_tareas()
    case 2:
        listar_tareas()
    case 3:
        eliminar_tareas()

