# Propuesta: reabrir-tarea

## Necesidad

Dar seguimiento a trabajo adicional en una tarea que se había dado por terminada.

## Requisito funcional

Permitir reabrir una tarea completada, es decir, que una tarea con `completed: true` pueda volver a `completed: false`.

## Qué cambia

- Se añade el endpoint `PUT /tasks/{task_id}/reopen`.
- Si la tarea está completada, pasa a `completed: false` y la API devuelve HTTP 200 con la tarea completa.
- Si la tarea ya está pendiente, la operación es idempotente: HTTP 200, se conserva `completed: false` y la respuesta incluye el mensaje `"La tarea ya está pendiente"`.
- Si el ID no existe, HTTP 404 con `detail: "Tarea no encontrada"`, igual que `complete`.

## Criterios de aceptación

1. **GIVEN** una tarea completada **WHEN** se reabre **THEN** la API devuelve HTTP 200 y `completed: false`.
2. **GIVEN** una tarea pendiente **WHEN** se intenta reabrir **THEN** la API devuelve HTTP 200, conserva `completed: false` e incluye el mensaje `"La tarea ya está pendiente"`.

El detalle formal está en `specs/tareas/spec.md`.

## Impacto

- **Código afectado:** únicamente `main.py` (un endpoint nuevo).
- **Especificaciones afectadas:** capacidad `tareas` (requisito nuevo, `ADDED`).
- **Compatibilidad:** sin cambios incompatibles. Los endpoints `GET /tasks`, `POST /tasks` y `PUT /tasks/{task_id}/complete` no se modifican.

## Fuera de alcance

- Cambios en `complete`, `create_task` o `list_tasks`.
- Extraer un helper compartido de búsqueda y 404 (el bucle se duplica a propósito, por el principio de cambio mínimo).
- Cambiar el almacenamiento en memoria.
- Tests automáticos (la verificación es manual en Swagger UI).
- Campos adicionales como `completed_at` o historial de estados.
- Borrado de tareas y su efecto sobre la generación de IDs (`len(tasks) + 1`); queda anotado como riesgo preexistente.