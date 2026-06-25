# Task Manager (CLI)

Ejercicio de practica en **Python** — gestion de tareas por consola.

Script CRUD en Python puro que permite gestionar una lista de tareas en memoria: crear, listar, buscar, completar y eliminar tareas, cada una identificada por un ID unico.

---

## Tecnologias

| Tecnologia | Detalle |
|---|---|
| Python | 3.x (sin dependencias externas) |
| Almacenamiento | Lista de diccionarios en memoria |
| Interfaz | Funciones importables / uso directo |

---

## Estructura del proyecto

```
Task_manager/
├── main.py    # Logica CRUD completa
└── README.md
```

---

## Funciones disponibles

**`create_task(title, description)`** - Crea una nueva tarea con ID autoincrementable, titulo, descripcion y estado `completed: False`.

**`get_all_tasks()`** - Retorna la lista completa de tareas almacenadas en memoria.

**`get_task_by_id(task_id)`** - Busca y retorna una tarea por su ID, o `None` si no existe.

**`mark_task_completed(task_id)`** - Marca una tarea como completada (`completed: True`).

**`delete_task(task_id)`** - Elimina una tarea de la lista por su ID.

---

## Uso

```python
from main import create_task, get_all_tasks, mark_task_completed, delete_task

# Crear tareas
create_task("Estudiar Python", "Repasar estructuras de datos")
create_task("Hacer ejercicio", "30 minutos de cardio")

# Listar todas
print(get_all_tasks())

# Completar tarea con ID 1
mark_task_completed(1)

# Eliminar tarea con ID 2
delete_task(2)
```

---

## Requisitos

- Python 3.x
- - Sin dependencias externas (no requiere `pip install`)
 
  - ---

  ## Proximos pasos

  A continuacion se listan mejoras identificadas para futuras iteraciones del proyecto.

  **1. Menu interactivo por consola** - Agregar un loop principal con opciones numeradas para que el usuario pueda operar el sistema sin modificar el codigo.

  **2. Persistencia con archivos JSON** - Guardar y cargar las tareas desde un archivo `tasks.json` para que los datos no se pierdan al cerrar el programa.

  **3. Filtros de listado** - Agregar funciones para listar solo tareas completadas o solo tareas pendientes.

  **4. Edicion de tareas** - Implementar una funcion `update_task(task_id, title, description)` para modificar el titulo o descripcion de una tarea existente.

  **5. Fechas de creacion y vencimiento** - Agregar timestamps a cada tarea usando el modulo `datetime` para registrar cuando fue creada y opcionalmente una fecha limite.

  **6. Refactor orientado a objetos** - Convertir el script procedural en clases (`Task`, `TaskManager`) para practicar POO en Python.

  **7. Tests unitarios** - Agregar un archivo `test_main.py` con pruebas usando `unittest` o `pytest` para cubrir cada funcion CRUD.

  **8. Completar la seccion About del repositorio** - Agregar topics relevantes en GitHub: `python`, `crud`, `cli`, `task-manager`, `beginner`.
