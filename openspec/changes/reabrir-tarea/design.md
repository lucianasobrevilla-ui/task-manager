# Diseño: reabrir-tarea

## Contexto

La aplicación es una API de tareas en Python con FastAPI, ejecutada con Uvicorn. Las tareas se guardan en la lista global `tasks` en memoria, y cada tarea es un diccionario `{"id", "title", "completed"}`. Los endpoints existentes son `GET /tasks`, `POST /tasks` y `PUT /tasks/{task_id}/complete`. Este último devuelve 404 con `"Tarea no encontrada"` si el ID no existe.

## Objetivos

- Permitir reabrir una tarea completada con `PUT /tasks/{task_id}/reopen`.
- Mantener las operaciones existentes, el almacenamiento en memoria y la convención de 404.
- Hacer el cambio mínimo y simétrico con `complete`.

## No objetivos

- Modificar `complete`, `create_task` o `list_tasks`.
- Introducir helpers, modelos de respuesta, persistencia o tests automáticos.
- Añadir fechas o historial de estados.

## Componentes que cambian

| Componente | Cambio |
|---|---|
| `main.py` | Se añade la función `reopen_task` registrada en `PUT /tasks/{task_id}/reopen`. |
| `openspec/changes/reabrir-tarea/` | Documentos del cambio (propuesta, especificación, diseño, tareas). |

No cambian: `list_tasks`, `create_task`, `complete_task`, la lista `tasks`, `TaskCreate` ni la dependencia de Uvicorn.

## Decisiones

1. **Endpoint simétrico a `complete`.** Mismo método (`PUT`), mismo patrón de ruta y misma búsqueda lineal por `id`.
2. **Idempotencia.** Reabrir una tarea pendiente no es un error: devuelve 200, no reescribe el estado e incluye el mensaje `"La tarea ya está pendiente"`. Reabrir dos veces produce el mismo resultado.
3. **Respuesta con la tarea completa.** Igual que `complete`. Sin modelo de respuesta nuevo.
4. **Mensaje como campo extra (opción a, confirmada por el equipo).** En el caso de tarea ya pendiente, la respuesta es el objeto de la tarea más `"message": "La tarea ya está pendiente"`. En la reapertura efectiva no hay `message`.
5. **El mensaje no se almacena.** Se añade a una copia del diccionario (`{**task, "message": ...}`), no al objeto guardado en `tasks`, para que no aparezca en `GET /tasks` ni en respuestas posteriores.
6. **Sin helper compartido.** El bucle de búsqueda y el 404 se duplican respecto a `complete` para no tocar código existente.
7. **404 idéntico a `complete`:** `HTTPException(status_code=404, detail="Tarea no encontrada")`.

## Esbozo de implementación (no aplicado)

```python
@app.put("/tasks/{task_id}/reopen")
def reopen_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            if not task["completed"]:
                return {**task, "message": "La tarea ya está pendiente"}
            task["completed"] = False
            return task
    raise HTTPException(status_code=404, detail="Tarea no encontrada")
```

## Riesgos y compromisos

- **Duplicación de código** con `complete`: aceptada de forma explícita por el equipo.
- **Forma de respuesta variable:** el campo `message` solo aparece en un caso. Es la contrapartida de mantener la tarea completa en la raíz de la respuesta. La alternativa (envoltorio `{"message", "task"}`) se descartó por diferir de `complete`.
- **Generación de IDs con `len(tasks) + 1`:** segura mientras no exista borrado. Preexistente y fuera de alcance; si algún día se añade `DELETE`, habrá que revisarla.
- **Estado global sin bloqueo y por proceso:** con varios workers de Uvicorn cada proceso tendría su propia lista. Preexistente y fuera de alcance.
- **Rutas con ID no numérico:** FastAPI responde 422 por la validación de `int`, igual que `complete`.

## Cómo se comprueba cada criterio (manual, en Swagger UI `/docs`)

**Criterio 1: reabrir una tarea completada**

1. `POST /tasks` con `{"title": "Prueba"}` crea la tarea con `completed: false`.
2. `PUT /tasks/1/complete` pasa `completed` a `true`.
3. `PUT /tasks/1/reopen`. Esperado: HTTP 200, `completed: false`, sin campo `message`.

**Criterio 2: reabrir una tarea pendiente**

1. Con la tarea 1 en `completed: false`, ejecutar `PUT /tasks/1/reopen`.
2. Esperado: HTTP 200, `completed: false` y `message: "La tarea ya está pendiente"`.

**Comprobaciones de las reglas acordadas**

3. `GET /tasks`: la tarea aparece con `completed: false` y sin el campo `message` (el mensaje no se filtra al almacenamiento).
4. `PUT /tasks/999/reopen`: HTTP 404 con `"Tarea no encontrada"`.

## Aprobación

Revisado por: [Giuliana Nuñez Luis Tamayo, Luciana Sobrevilla]
Decisión: se confirma el campo `message` como campo extra solo cuando la tarea ya está pendiente.
Motivo: mantiene la tarea completa en la raíz de la respuesta, igual que `complete`, y evita crear un modelo nuevo (KISS).