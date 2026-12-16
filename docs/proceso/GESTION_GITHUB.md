# Gestión de GitHub

**Dueño:** Tech Lead · Este documento es la **configuración del repositorio**. Cómo contribuir está en [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

## Ajustes del repositorio

- Rama por defecto: `main`.
- Eliminar automáticamente las ramas fusionadas.
- Métodos de merge habilitados: Merge y Squash (el de `main` se restringe por regla de rama).
- Activar: alertas de dependencias (Dependabot), escaneo de secretos y *push protection*.

## Ramas protegidas

### `develop`

- Pull Request obligatorio, 1 aprobación, aprobaciones obsoletas descartadas con commits nuevos.
- Check obligatorio: **`ci-gate`**.
- Sin *force-push* ni eliminación.
- Merge o Squash. Rebase no permitido.

### `main`

- Pull Request obligatorio, 1 aprobación, aprobaciones obsoletas descartadas.
- Check obligatorio: **`ci-gate`**.
- Sin *force-push* ni eliminación.
- Solo Merge. El merge final lo coordina el Tech Lead, por hitos.

## CI

El workflow `.github/workflows/ci.yml` corre solo lo que cambió (backend, frontend, ai-core, documentación y secretos) y termina en el job `ci-gate`. **Solo `ci-gate` se marca como requerido**: si se marcan los jobs sueltos, un PR que no toca un módulo queda esperando para siempre.

Requisitos para que corra cada job: **PENDIENTE** hasta cerrar el stack (por ejemplo, el archivo de dependencias del backend).

## CODEOWNERS

El archivo [`.github/CODEOWNERS`](../../.github/CODEOWNERS) asigna revisores por carpeta.

- **PENDIENTE:** sustituir los marcadores (`@TECH-LEAD`, `@BACKEND-REF`, etc.) por usuarios o equipos reales con permiso de escritura. Con marcadores, GitHub señala errores y no solicita revisiones.
- Se **solicita** la revisión de los code owners, pero **no se exige** su aprobación: la opción “Require review from Code Owners” es global de la regla de rama y haría depender cada PR de una sola persona.
- No hay regla comodín (`*`), para no convertir al Tech Lead en revisor de todo.
- Los cambios en `.github/`, en contratos y en el propio CODEOWNERS pasan por el Tech Lead por convención.

## CODEOWNERS

El archivo [`.github/CODEOWNERS`](../../.github/CODEOWNERS) asigna revisores por carpeta.

- **PENDIENTE:** sustituir los marcadores (`@TECH-LEAD`, `@BACKEND-REF`, etc.) por usuarios o equipos reales con permiso de escritura. Con marcadores, GitHub señala errores y no solicita revisiones.
- Se **solicita** la revisión de los code owners, pero **no se exige** su aprobación: la opción “Require review from Code Owners” es global de la regla de rama y haría depender cada PR de una sola persona.
- No hay regla comodín (`*`), para no convertir al Tech Lead en revisor de todo.
- Los cambios en `.github/`, en contratos y en el propio CODEOWNERS pasan por el Tech Lead por convención.

## Etiquetas

| Grupo | Etiquetas |
|---|---|
| Tipo | `feature`, `fix`, `task`, `docs` |
| Squad | `backend`, `frontend`, `ia-datos`, `qa-devops` |
| Prioridad | `mvp`, `mvp-basico`, `extra` |
| Estado | `bloqueado`, `necesita-contrato` |

## GitHub Projects

Un tablero con columnas **Backlog, Ready, In progress, Review, Done** y campos de squad, prioridad y semana. Los issues se crean desde las plantillas de `.github/ISSUE_TEMPLATE/`.

## Hitos (Milestones)

| Milestone | Fecha estimada |
|---|---|
| v0.1 | 20 de diciembre de 2026 |
| v0.5 | 3 de enero de 2027 |
| v1.0 | 10 de enero de 2027 |

Cada versión se publica con una etiqueta (*tag*) y notas de versión al fusionar a `main`.

## Permisos

| Rol en el equipo | Permiso en GitHub |
|---|---|
| Tech Lead | Administración |
| Resto del equipo | Escritura (sin acceso para saltarse las reglas de ramas) |

## Secretos y variables

- Los secretos viven en *Secrets* del repositorio, nunca en el código.
- `.env.example` documenta los nombres sin valores.
- Si se filtra un secreto: se **revoca primero** y se limpia el historial después.

## Primeros issues de configuración

El backlog completo, con estos y todos los demás issues, está en [`BACKLOG_INICIAL.md`](BACKLOG_INICIAL.md); se crea con [`scripts/github/`](../../scripts/github/README.md).

El backlog completo, con estos y todos los demás issues, está en [`BACKLOG_INICIAL.md`](BACKLOG_INICIAL.md); se crea con [`scripts/github/`](../../scripts/github/README.md).

1. Crear el repositorio y la estructura base.
2. Activar la protección de ramas y el check `ci-gate`.
3. Subir el workflow de CI y las plantillas.
4. Crear etiquetas, milestones y el tablero.
5. Activar Dependabot y el escaneo de secretos.
