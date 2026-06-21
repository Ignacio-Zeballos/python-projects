"""
Crud de script para llevar a cabo una agenda de tareas.
"""

tasks= []
next_id = 1

def create_task( title, description):
    global next_id
    dicc = {"id": next_id , "title": title , "description": description ,"completed": False}
    tasks.append(dicc)
    next_id += 1
    return dicc

def get_all_tasks():
    return tasks

def get_task_by_id(task_id):
    for tarea in tasks:
        if tarea["id"] == task_id:
            return tarea
    return None

def mark_task_completed(task_id):
    tarea = get_task_by_id(task_id)
    if tarea is None :
        return None
    else:
        tarea["completed"]= True
    return tarea

def delete_task(task_id):
    task = get_task_by_id(task_id)
    if task is None:
        return False
    else:
        tasks.remove(task)
        return True
