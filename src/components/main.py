import json

# Definir la ruta del archivo JSON donde estan las tareas
ruta = "src/database/task.json"

# Cargar las tareas existentes desde el archivo JSON
try:
    with open(ruta, 'r') as datos:
        tareas = json.load(datos)
except (FileNotFoundError, json.JSONDecodeError):
    tareas = {}

# Función para agregar tareas
def agregar_tareas():
    if tareas:
        index = str(max(int(i) for i in tareas.keys()) + 1)
    else:
        index = "1"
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

# Función para marcar tareas como completadas
def completar_tarea():
    if not tareas:
        print("No hay tareas para marcar como completadas.")
        return

    while True:
        print("\n--- Tareas disponibles ---")
        listar_tareas()
        print("--------------------------")
        id = input("Ingrese el ID de la tarea a marcar como completada (o escriba 'exit' para cancelar): ").strip()

        if id.lower() in ("exit", "salir", "cancel"):
            print("Operación cancelada.")
            return

        if id not in tareas:
            print("Ese ID no existe. Intenta de nuevo.")
            continue

        tareas[id]["estado"] = 1
        with open(ruta, "w") as datos:
            json.dump(tareas, datos, indent=4)
        print("Tarea marcada como completada.")
        return

# Función para eliminar tareas
def eliminar_tareas():
    if not tareas:
        print("No hay tareas para eliminar.")
        return

    while True:
        print("\n--- Tareas disponibles ---")
        listar_tareas()
        print("--------------------------")
        id = input("Ingrese el ID a eliminar (o escriba 'exit' para cancelar): ").strip()

        if id.lower() in ("exit", "salir", "cancel"):
            print("Operación cancelada.")
            return

        if id not in tareas:
            print("Ese ID no existe. Intenta de nuevo.")
            continue

        del tareas[id]
        with open(ruta, "w") as datos:
            json.dump(tareas, datos, indent=4)
        print("Tarea eliminada.")
        return


print("1. Agregar tarea")
print("2. Listar tareas")
print("3. Eliminar tarea")
print("4. Marcar tarea como completada")
indx = int(input("Elije que quieres hacer: "))

match indx:
    case 1:
        agregar_tareas()
    case 2:
        listar_tareas()
    case 3:
        eliminar_tareas()
    case 4:
        completar_tarea()

