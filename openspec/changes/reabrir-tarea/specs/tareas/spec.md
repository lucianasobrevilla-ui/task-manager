# Especificación: tareas

## ADDED Requirements

### Requirement: Reabrir una tarea completada

La API SHALL exponer `PUT /tasks/{task_id}/reopen` para devolver una tarea completada al estado pendiente. La operación SHALL ser idempotente y SHALL devolver la tarea completa en la respuesta, igual que `PUT /tasks/{task_id}/complete`. Si el ID no existe, la API SHALL responder HTTP 404 con `detail: "Tarea no encontrada"`.

#### Scenario: Reabrir una tarea completada

- **GIVEN** existe una tarea con `completed: true`
- **WHEN** se reabre la tarea mediante `PUT /tasks/{task_id}/reopen`
- **THEN** la API devuelve HTTP 200
- **AND** la respuesta contiene la tarea completa con `completed: false`
- **AND** la respuesta no incluye el campo `message`

#### Scenario: Reabrir una tarea que ya está pendiente

- **GIVEN** existe una tarea con `completed: false`
- **WHEN** se intenta reabrir la tarea mediante `PUT /tasks/{task_id}/reopen`
- **THEN** la API devuelve HTTP 200
- **AND** la tarea conserva `completed: false`
- **AND** la respuesta incluye el mensaje `"La tarea ya está pendiente"`

#### Scenario: Reabrir una tarea que no existe

- **GIVEN** no existe ninguna tarea con el ID indicado
- **WHEN** se intenta reabrir la tarea mediante `PUT /tasks/{task_id}/reopen`
- **THEN** la API devuelve HTTP 404
- **AND** el cuerpo contiene `detail: "Tarea no encontrada"`