# task-manager-cli (Python)

Aplicación sencilla en Python para administrar tareas desde la terminal usando un archivo JSON como “base de datos”.

## Funcionalidades
- Agregar tarea (título + descripción opcional)
- Listar tareas
- Eliminar tarea por ID (con validación y opción de cancelar)
- Marcar tarea como completada por ID (con validación y opción de cancelar)

Persistencia en: `src/database/task.json`

## Requisitos
- Python 3.10+ (recomendado)

## Estructura del proyecto

```
.
└── src
    ├── components
    │   └── main.py
    └── database
        ├── task.example.json
        └── task.json   # (local, ignorado por git)
```

## Cómo ejecutar

1) (Opcional pero recomendado) Crea el archivo local de tareas desde la plantilla:

```bash
cp src/database/task.example.json src/database/task.json
```

En Windows PowerShell:
```powershell
Copy-Item src\database\task.example.json src\database\task.json
```

2) Ejecuta el programa desde la raíz del proyecto:

```bash
python src/components/main.py
```

Luego selecciona una opción del menú:
1. Agregar tarea  
2. Listar tareas  
3. Eliminar tarea  
4. Marcar tarea como completada  

## Formato del JSON

Ejemplo:

```json
{
  "1": { 
    "titulo": "Estudiar Python", 
    "descripcion": "Repasar JSON y archivos", 
    "estado": 0 
    },
  "2": { 
    "titulo": "Enviar hoja de vida", 
    "descripcion": "", 
    "estado": 1 
    }
}
```

- `estado = 0`: Pendiente  
- `estado = 1`: Completada  

## Próximas mejoras (ideas)
- Editar tareas (título/descripción)
- Filtrar listado (pendientes / completadas)
- Ordenar por ID
- Convertir el menú en CLI real con argumentos (`argparse`)
- Agregar tests con `pytest`
