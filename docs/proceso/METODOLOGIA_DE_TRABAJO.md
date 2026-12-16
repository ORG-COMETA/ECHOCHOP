# Metodología de trabajo

**Dueño:** coordinación de producto · Las reglas de contribución están en [`CONTRIBUTING.md`](../../CONTRIBUTING.md) y la configuración del repositorio en [Gestión de GitHub](GESTION_GITHUB.md).

## Enfoque

Scrum ligero con tablero Kanban y **sprints semanales** (5 en total). Se entrega en rebanadas verticales pequeñas: interfaz, API, datos y respuesta visible, no capas aisladas.

## Equipo (8 personas, roles que se pueden cubrir)

| Rol | Responsabilidad |
|---|---|
| Tech Lead | Arquitectura, contratos y merge a `main` |
| Coordinación de producto | Prioridad, backlog, demo y pitch |
| Backend | API, pagos, carrito, pedidos y autenticación |
| Frontend | Tienda, checkout, dashboard y componentes |
| IA y Datos | Eco-Copilot, catálogo, factores y metodología |
| QA y DevOps | Pruebas, CI/CD, Docker y despliegue |

Cada squad tiene un **referente**. Para el conocimiento crítico (pagos, despliegue, metodología) hay un **suplente**.

## Ceremonias

| Ceremonia | Cuándo | Duración | Resultado |
|---|---|---|---|
| Planificación del sprint | Inicio de semana | 45 min | Objetivo del sprint y tareas Ready |
| Daily | Diaria | 10 min | Qué hice, qué haré, qué me bloquea |
| Demo interna | Fin de semana de trabajo | 30 min | Se muestra lo integrado en `develop` |
| Retrospectiva | Después de la demo | 20 min | Una mejora concreta para el siguiente sprint |

Los horarios exactos son **PENDIENTE** hasta confirmar la disponibilidad del equipo.

## Tablero

```text
Backlog → Ready → In progress → Review → Done
```

Límite propuesto: máximo 2 tareas en curso por persona. La Definición de Listo y de Terminado vive en `CONTRIBUTING.md`.

## Plan de 5 semanas

| Sem. | Fechas | Objetivo | Hito |
|---|---|---|---|
| 1 | 7 - 13 dic | Cimientos: repo, CI, contratos, modelo de datos, diseño y metodología | Base técnica lista |
| 2 | 14 - 20 dic | Núcleo: catálogo, motor de huella, badges y cuentas | v0.1 a `main` |
| 3 | 21 - 27 dic | Carrito, checkout y Copilot con 3 herramientas | Flujo de compra completo |
| 4 | 28 dic - 3 ene | Integración: dashboard, panel de marca y pruebas E2E | v0.5 MVP completo |
| 5 | 4 - 10 ene | Extras, congelamiento, video de respaldo, pitch y README | v1.0 final |

**Alerta:** las semanas 3 y 4 coinciden con Navidad y Año Nuevo. Confirmar la disponibilidad del equipo antes de empezar.

## Comunicación

| Qué | Dónde |
|---|---|
| Dudas y bloqueos del día | Canal del equipo y daily |
| Cambios en contratos | Hilo “Arquitectura y Contratos API” |
| Decisiones técnicas | ADR en `docs/arquitectura/adr/` |
| Estado de tareas | Tablero de GitHub Projects |

## Reglas del equipo (propuestas)

1. Un PR no espera revisión más de un día hábil sin que alguien lo tome.
2. Los bloqueos se avisan en el daily, no al final de la semana.
3. Congelamiento de funcionalidades al inicio de la semana 5.
4. Los extras solo entran si el MVP está estable.
5. Se prepara la demo y el video de respaldo desde la semana 4.

## Riesgos principales

| Riesgo | Mitigación |
|---|---|
| Alcance excesivo | MVP primero y extras condicionados |
| Disponibilidad en fiestas | Confirmar y repartir carga desde el inicio |
| Cifras sin respaldo | Metodología pública, fuentes y nivel de confianza |
| El Copilot inventa | Solo herramientas y pruebas con preguntas trampa |
| Frontend bloqueado por backend | Mocks desde el día 1 con el contrato acordado |
| Falla de la demo | Video de respaldo y datos precargados |
