# Tareas: reabrir-tarea

Todas las tareas están pendientes. El cambio se detiene antes de implementar.

## 1. Cierre de puntos abiertos

- [x] 1.1 Confirmar con el equipo la forma del mensaje (campo extra `message`, opción a) y su nombre.

## 2. Implementación en `main.py`

- [ ] 2.1 Añadir `reopen_task` con `@app.put("/tasks/{task_id}/reopen")`.
- [ ] 2.2 Si la tarea existe y está completada, poner `completed = False` y devolver la tarea completa (HTTP 200, sin `message`).
- [ ] 2.3 Si la tarea existe y ya está pendiente, devolver una copia `{**task, "message": "La tarea ya está pendiente"}` sin modificar el objeto guardado (HTTP 200).
- [ ] 2.4 Si el ID no existe, lanzar `HTTPException(status_code=404, detail="Tarea no encontrada")`.
- [ ] 2.5 Confirmar que `list_tasks`, `create_task` y `complete_task` no han cambiado.

## 3. Verificación manual en Swagger UI (`/docs`)

- [ ] 3.1 **Criterio 1:** crear tarea, completarla y reabrirla. Esperado: 200, `completed: false`, sin `message`.
- [ ] 3.2 **Criterio 2:** reabrir una tarea pendiente. Esperado: 200, `completed: false` y `message: "La tarea ya está pendiente"`.
- [ ] 3.3 `GET /tasks` tras los pasos anteriores: sin campo `message` en ninguna tarea.
- [ ] 3.4 `PUT /tasks/999/reopen`: 404 con `"Tarea no encontrada"`.
- [ ] 3.5 Ciclo completar, reabrir, completar: cada paso devuelve el estado esperado.

## 4. Cierre

- [ ] 4.1 Revisar el diff: en `main.py` solo debe aparecer el endpoint nuevo.
- [ ] 4.2 Archivar el cambio en OpenSpec una vez verificado.