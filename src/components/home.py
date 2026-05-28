import json
import sys

# variables globales
global index

# Cargar las tareas existentes desde el archivo JSON
try:
    with open("src/database/task.json", 'r') as datos:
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

    with open("src/database/task.json", 'w') as datos:
        json.dump(tareas, datos, indent=4)

# Funcion para listar las tareas
def listar_tareas():
    for id in tareas:
        print( "ID:", id, "-","Titulo: ",tareas[id]["titulo"], "-","Descripcion", tareas[id]["descripcion"], "-","Estado: ", "Completada" if tareas[id]["estado"] == 1 else "Pendiente")