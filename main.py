from fastapi import FastAPI, HTTPException

app = FastAPI(title="Task Manager API")
tasks = []

@app.get("/tasks")
def list_tasks():
    return tasks

from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str

@app.post("/tasks")
def create_task(data: TaskCreate):
    task = {
        "id": len(tasks) + 1,
        "title": data.title,
        "completed": False,
    }
    tasks.append(task)
    return task

@app.put("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task
    raise HTTPException(status_code=404, detail="Tarea no encontrada")

# Reabrir una tarea completada
@app.put("/tasks/{task_id}/reopen")
def reopen_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            if not task["completed"]:
                return {**task, "message": "La tarea ya está pendiente"}
            task["completed"] = False
            return task
    raise HTTPException(status_code=404, detail="Tarea no encontrada")