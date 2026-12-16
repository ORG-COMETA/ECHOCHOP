# Backlog inicial y configuración de issues

**Versión:** 1.0 (propuesta) · **Dueño:** coordinación de producto con el Tech Lead · **Total:** 103 issues, de la configuración del repositorio a la entrega final.

Este documento es la lista de trabajo desde cero. Los datos viven en [`scripts/github/backlog.csv`](../../scripts/github/backlog.csv) y un script los convierte en issues, etiquetas e hitos de GitHub (ver [`scripts/github/README.md`](../../scripts/github/README.md)). Las reglas de cómo se trabaja cada issue están en [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

> **Importante:** las claves (por ejemplo `REPO-01`) son solo para planificar el backlog inicial. Las ramas, los commits y los PR usan **el número que GitHub asigna al issue**, como indica `CONTRIBUTING.md`.

## 1. Cómo se usa

1. Hacer los pasos manuales de la sección 2 (crear el repositorio y proteger las ramas).
2. Probar el script en modo de simulación y revisar lo que crearía.
3. Crear etiquetas, hitos e issues con el script.
4. Agregar los issues al tablero y mover a **Ready** los de la semana 1 que cumplan la Definición de Listo.
5. A partir de ahí, cada persona toma un issue de **Ready**, crea su rama `feature/<número>-descripcion` y abre un PR.

## 2. Orden de arranque (día 1)

| Orden | Issue | Quién | Nota |
|---|---|---|---|
| 1 | REPO-01 Crear el repositorio y la estructura | Tech Lead | Todo lo demás depende de esto |
| 2 | REPO-04 Etiquetas, hitos y tablero | Producto | Se puede hacer con el script |
| 3 | REPO-02 Reglas de rama | Tech Lead | El check `ci-gate` se exige después de REPO-05 |
| 4 | REPO-03 CODEOWNERS y permisos | Tech Lead | Sustituir los marcadores por usuarios reales |
| 5 | REPO-05, REPO-06, REPO-07 CI, plantillas y seguridad | QA y DevOps, Tech Lead | En paralelo |
| 6 | ARQ-01 a ARQ-06 Decisiones de stack | Cada squad | Encuesta de dominio y ADR; desbloquean Docker y código |
| 7 | ARQ-07 Aprobar el contrato OpenAPI | Tech Lead | Desbloquea el mock y el trabajo en paralelo |
| 8 | DAT-01 y DAT-02 Fuentes y metodología | IA y Datos | Desbloquean el motor de huella |
| 9 | UI-01, UI-02, UI-04 Figma, componentes y logo | Frontend, Producto | Antes de programar pantallas |

**Ruta crítica:** REPO-01 → ARQ-01 a ARQ-04 → INF-01 → ARQ-09 (walking skeleton) → CAT-01 a CAT-04 → COM-01 a COM-05 y COP-02 a COP-04. Si algo de esta cadena se atrasa, se atrasa todo.

## 3. Hitos (milestones)

| Hito | Fecha | Issues |
|---|---|---|
| S1 · Cimientos | 13 de diciembre de 2026 | 28 |
| v0.1 · Núcleo del MVP | 20 de diciembre de 2026 | 24 |
| S3 · Compra y Copilot | 27 de diciembre de 2026 | 15 |
| v0.5 · MVP completo | 3 de enero de 2027 | 22 |
| v1.0 · Entrega | 10 de enero de 2027 | 14 |

Los releases `v0.1`, `v0.5` y `v1.0` son los hitos de `main`; **S1** y **S3** cierran la semana de cimientos y la de compra y Copilot.

## 4. Etiquetas

| Grupo | Etiquetas |
|---|---|
| Tipo | `feature`, `fix`, `task`, `docs` |
| Squad | `backend`, `frontend`, `ia-datos`, `qa-devops`, `tech-lead`, `producto` |
| Prioridad | `mvp`, `mvp-basico`, `extra` |
| Área | `area:repo`, `area:arquitectura`, `area:infra`, `area:datos`, `area:interfaz`, `area:cuentas`, `area:huella`, `area:catalogo`, `area:compra`, `area:copilot`, `area:impacto`, `area:marca`, `area:contenido`, `area:calidad`, `area:entrega`, `area:extras` |
| Estado | `bloqueado`, `necesita-contrato`, `decision-pendiente` |

## 5. Tablero (GitHub Projects)

- **Columnas:** Backlog, Ready, In progress, Review, Done.
- **Campos:** squad, prioridad, semana y área.
- **Vistas útiles:** una por squad, una por hito y una de bloqueados.
- **Límite propuesto:** máximo 2 tareas en curso por persona.
- Un issue pasa a **Ready** solo si cumple la Definición de Listo de `CONTRIBUTING.md`: criterios de aceptación verificables, contrato o diseño asociado si aplica, dependencias identificadas, tamaño de pocos días y responsable.

## 6. CODEOWNERS

El archivo [`.github/CODEOWNERS`](../../.github/CODEOWNERS) pide revisión automática según la carpeta que cambia el PR.

- Los marcadores (`@TECH-LEAD`, `@BACKEND-REF`, etc.) son **PENDIENTE**: hay que sustituirlos por usuarios o equipos reales con permiso de escritura (issue REPO-03). Mientras tanto, GitHub marcará errores en el archivo.
- **Se recomienda no exigir** la opción “Require review from Code Owners” en las ramas: es una opción global de la regla y haría que cada PR dependa de la persona dueña de la carpeta. Con 8 personas y 5 semanas se prefiere que los code owners **se soliciten**, no que bloqueen.
- No hay regla comodín (`*`): evita que el Tech Lead sea revisor automático de todos los PR.
- Los cambios en contratos, en `.github/` y en el propio CODEOWNERS pasan por el Tech Lead por convención del equipo.

## 7. Qué NO convertir en issue todavía

- Kubernetes, buses de mensajes o microservicios.
- Funciones fuera del reto: favoritos, boletín, formulario de contacto, reseñas.
- Extras mientras el MVP no esté estable.
- Comandos de instalación de cada módulo: se documentan cuando existan y estén verificados.

## 8. Resumen

| Por prioridad | Issues |
|---|---|
| MVP | 82 |
| MVP básico | 13 |
| Extra | 8 |

| Por squad | Issues |
|---|---|
| Tech Lead | 10 |
| Backend | 28 |
| Frontend | 28 |
| IA y Datos | 13 |
| QA y DevOps | 16 |
| Producto | 8 |

## 9. Issues por área

Columnas: clave, título, squad, prioridad, hito y dependencias. Los criterios de aceptación completos están en `backlog.csv` y en el cuerpo de cada issue.


### Repositorio y proceso

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| REPO-01 | Crear el repositorio y la estructura de carpetas | Tech Lead | MVP | S1 | — |
| REPO-02 | Proteger main y develop con reglas de rama | Tech Lead | MVP | S1 | REPO-01 |
| REPO-03 | Definir CODEOWNERS y permisos del equipo | Tech Lead | MVP | S1 | REPO-01 |
| REPO-04 | Crear etiquetas, hitos y tablero del proyecto | Producto | MVP | S1 | REPO-01 |
| REPO-05 | Subir el workflow de CI y exigir el check ci-gate | QA y DevOps | MVP | S1 | REPO-01, REPO-02 |
| REPO-06 | Subir las plantillas de issues y de Pull Request | Tech Lead | MVP | S1 | REPO-01 |
| REPO-07 | Activar Dependabot, escaneo de secretos y push protection | QA y DevOps | MVP | S1 | REPO-01 |
| REPO-08 | Configurar secretos y variables del repositorio | QA y DevOps | MVP | S1 | REPO-01 |
| REPO-09 | Acordar ceremonias, horarios y disponibilidad en las fiestas | Producto | MVP | S1 | — |
| REPO-10 | Publicar el índice de documentación y los documentos vivos | Producto | MVP | S1 | REPO-01 |

### Arquitectura y decisiones

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| ARQ-01 | Cerrar la decisión del framework de backend (ADR) | Tech Lead | MVP | S1 | — |
| ARQ-02 | Cerrar TypeScript o JavaScript en el frontend (ADR) | Frontend | MVP | S1 | — |
| ARQ-03 | Confirmar la base de datos y la estrategia de migraciones (ADR) | Backend | MVP | S1 | — |
| ARQ-04 | Cerrar el SDK del agente y el proveedor de LLM (ADR) | IA y Datos | MVP | S1 | — |
| ARQ-05 | Cerrar la pasarela de pago y el país del comercio (ADR) | Backend | MVP | S1 | — |
| ARQ-06 | Cerrar el hosting y el despliegue (ADR) | QA y DevOps | MVP | S1 | — |
| ARQ-07 | Aprobar el contrato OpenAPI v0.1 | Tech Lead | MVP | S1 | ARQ-01, ARQ-02 |
| ARQ-08 | Aprobar el modelo de datos y el diccionario | IA y Datos | MVP | S1 | ARQ-03 |
| ARQ-09 | Construir el walking skeleton | Tech Lead | MVP | S1 | ARQ-01, ARQ-02, ARQ-03, INF-01 |

### Infraestructura

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| INF-01 | Crear el Docker Compose del entorno local | QA y DevOps | MVP | S1 | ARQ-01, ARQ-02, ARQ-03, ARQ-04 |
| INF-02 | Crear los Dockerfile de cada módulo | QA y DevOps | MVP | S1 | INF-01 |
| INF-03 | Levantar un servidor de pruebas (mock) desde openapi.yaml | QA y DevOps | MVP | S1 | ARQ-07 |
| INF-04 | Agregar endpoints /health y logs estructurados | Backend | MVP | v0.1 | INF-01 |
| INF-05 | Desplegar el entorno de integración desde develop | QA y DevOps | MVP | v0.5 | ARQ-06, INF-02 |
| INF-06 | Desplegar la demo desde main y preparar la lista previa | QA y DevOps | MVP | v1.0 | INF-05 |

### Datos y metodología de huella

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| DAT-01 | Elegir y citar las fuentes de factores de emisión | IA y Datos | MVP | S1 | — |
| DAT-02 | Completar la metodología de huella v1.0 y la tabla de equivalencias | IA y Datos | MVP | S1 | DAT-01 |
| DAT-03 | Crear el catálogo sintético de 40 a 60 productos | IA y Datos | MVP | v0.1 | DAT-02, ARQ-08 |
| DAT-04 | Fijar los umbrales de eco-badges por categoría | IA y Datos | MVP | v0.1 | DAT-03 |
| DAT-05 | Crear usuarios de demostración y el script de reinicio de datos | IA y Datos | MVP | v0.1 | DAT-03 |

### Interfaz y diseño

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| UI-01 | Crear el archivo de Figma con tokens y estilos de texto | Frontend | MVP | S1 | ARQ-02 |
| UI-02 | Diseñar los componentes de tarjeta, badge, confianza, swap, desglose y métrica | Frontend | MVP | S1 | UI-01 |
| UI-03 | Diseñar el flujo de compra en escritorio y móvil | Frontend | MVP | v0.1 | UI-02 |
| UI-04 | Elegir el logo y la identidad visual | Producto | MVP | S1 | — |
| UI-05 | Crear el archivo de strings es.json con el microcopy del MVP | Frontend | MVP | v0.1 | ARQ-02 |
| UI-06 | Crear la estructura base del frontend: rutas, layout, navbar y pie | Frontend | MVP | v0.1 | ARQ-09, UI-01 |
| UI-07 | Implementar los componentes compartidos y los estados vacío, carga y error | Frontend | MVP | v0.1 | UI-06, UI-02, UI-05 |

### Cuentas y roles

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| CUE-01 | Registro con consentimiento explícito de datos | Backend | MVP | v0.1 | ARQ-07, ARQ-09 |
| CUE-02 | Inicio de sesión, tokens y roles | Backend | MVP | v0.1 | CUE-01 |
| CUE-03 | Pantallas de acceso y registro | Frontend | MVP | v0.1 | UI-07, CUE-02 |
| CUE-04 | Menú de usuario por rol y guardas de ruta | Frontend | MVP | v0.1 | CUE-03 |
| CUE-05 | Eliminar la cuenta y sus datos personales | Backend | MVP básico | v0.5 | CUE-02 |
| CUE-06 | Mi perfil (P-10) | Frontend | MVP básico | v0.5 | CUE-02 |

### Motor de huella

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| HUE-01 | Motor de cálculo de huella con pruebas unitarias | IA y Datos | MVP | v0.1 | DAT-02, ARQ-08, ARQ-09 |
| HUE-02 | Niveles de impacto y de confianza | IA y Datos | MVP | v0.1 | HUE-01, DAT-04 |
| HUE-03 | Endpoint de metodología | Backend | MVP | v0.1 | HUE-02 |
| HUE-04 | Pantalla de metodología (P-11) | Frontend | MVP básico | v0.5 | HUE-03, UI-07 |

### Catálogo

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| CAT-01 | Modelo de datos y migraciones del catálogo | Backend | MVP | v0.1 | ARQ-08, ARQ-09 |
| CAT-02 | Listado de productos con filtros y orden | Backend | MVP | v0.1 | CAT-01, DAT-03 |
| CAT-03 | Detalle de producto y desglose de huella | Backend | MVP | v0.1 | CAT-02, HUE-02 |
| CAT-04 | Alternativas de menor impacto | Backend | MVP | v0.1 | CAT-03 |
| CAT-05 | Catálogo con filtros (P-02) | Frontend | MVP | v0.1 | UI-07, CAT-02 |
| CAT-06 | Detalle de producto (P-03) | Frontend | MVP | v0.1 | UI-07, CAT-03 |
| CAT-07 | Inicio (P-01) | Frontend | MVP | v0.1 | UI-07, CAT-02 |

### Carrito y checkout

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| COM-01 | Carrito con huella total | Backend | MVP | S3 | CUE-02, CAT-03 |
| COM-02 | Swap sostenible en el carrito | Backend | MVP | S3 | COM-01, CAT-04 |
| COM-03 | Checkout idempotente con pago en modo de prueba | Backend | MVP | S3 | COM-01, ARQ-05 |
| COM-04 | Webhook de pagos y estados del pedido | Backend | MVP | S3 | COM-03 |
| COM-05 | Pedidos del usuario con impacto | Backend | MVP | S3 | COM-03 |
| COM-06 | Carrito y tarjeta de swap (P-04) | Frontend | MVP | S3 | COM-02, UI-07 |
| COM-07 | Checkout (P-05) | Frontend | MVP | S3 | COM-03, COM-06 |
| COM-08 | Confirmación y mis pedidos (P-06, P-08) | Frontend | MVP | S3 | COM-05, COM-07 |

### Eco-Copilot

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| COP-01 | Esqueleto del servicio ai-core: /health y /v1/chat | IA y Datos | MVP | S3 | ARQ-04, ARQ-07 |
| COP-02 | Herramientas internas del Copilot con clave interna | Backend | MVP | S3 | CAT-04, COP-01 |
| COP-03 | Agente con tres herramientas y reglas de respuesta | IA y Datos | MVP | S3 | COP-02 |
| COP-04 | Puerta de entrada POST /copilot/messages con límites de uso | Backend | MVP | S3 | COP-03 |
| COP-05 | Widget del Eco-Copilot | Frontend | MVP | S3 | COP-04, UI-07 |
| COP-06 | Prompts versionados y set de 20 preguntas trampa | IA y Datos | MVP | S3 | COP-03 |
| COP-07 | Herramienta de carrito sostenible por presupuesto | IA y Datos | MVP | v0.5 | COP-03, COM-01 |

### Impacto del usuario

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| IMP-01 | Impacto del usuario y equivalencias | Backend | MVP | v0.5 | COM-05, DAT-02 |
| IMP-02 | Dashboard de impacto e imagen compartible (P-09) | Frontend | MVP | v0.5 | IMP-01, UI-07 |

### Panel de marca

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| MAR-01 | Productos de la marca (CRUD) e inventario | Backend | MVP básico | v0.5 | CUE-02, CAT-01 |
| MAR-02 | Vista previa de huella en vivo | Backend | MVP básico | v0.5 | MAR-01, HUE-01 |
| MAR-03 | Pedidos y métricas de la marca | Backend | MVP básico | v0.5 | MAR-01, COM-05 |
| MAR-04 | Certificaciones | Backend | MVP básico | v0.5 | MAR-01 |
| MAR-05 | Trazabilidad de origen y transporte | Backend | MVP básico | v0.5 | CAT-03 |
| MAR-06 | Panel de marca: dashboard y lista de productos (M-01, M-02) | Frontend | MVP básico | v0.5 | MAR-03, UI-07 |
| MAR-07 | Crear y editar producto con calculadora en vivo (M-03) | Frontend | MVP básico | v0.5 | MAR-02, MAR-06 |
| MAR-08 | Pedidos, inventario y certificaciones de la marca (M-04, M-05) | Frontend | MVP básico | v0.5 | MAR-03, MAR-04 |

### Contenido educativo

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| CNT-01 | Artículos educativos | Backend | MVP básico | v0.5 | ARQ-09 |
| CNT-02 | Aprende (P-12) y Sobre nosotros (P-13) | Frontend | MVP básico | v0.5 | CNT-01, UI-07 |

### Calidad

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| CAL-01 | Plan de pruebas por hito y criterios de salida | QA y DevOps | MVP | S1 | REPO-04 |
| CAL-02 | Pruebas de contrato contra openapi.yaml | QA y DevOps | MVP | v0.1 | ARQ-07, CAT-02 |
| CAL-03 | E2E del recorrido crítico | QA y DevOps | MVP | S3 | COM-07, COM-08 |
| CAL-04 | Ejecutar el set de preguntas trampa en el CI | QA y DevOps | MVP | v0.5 | COP-06 |
| CAL-05 | Revisión de accesibilidad y rendimiento por pantalla | QA y DevOps | MVP | v0.5 | CAT-05, COM-08 |
| CAL-06 | Pruebas de usabilidad con 3 a 5 personas | QA y DevOps | MVP | v0.5 | UI-03 |
| CAL-07 | Revisión de seguridad básica | QA y DevOps | MVP | v0.5 | COM-04 |

### Releases y entrega

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| REL-01 | Publicar la versión v0.1 | Tech Lead | MVP | v0.1 | CAT-06, CAL-02 |
| REL-02 | Publicar la versión v0.5 | Tech Lead | MVP | v0.5 | CAL-03, IMP-02 |
| ENT-01 | Congelar funcionalidades y publicar v1.0 | Tech Lead | MVP | v1.0 | REL-02 |
| ENT-02 | README final y guía de ejecución verificada | Producto | MVP | v1.0 | INF-06 |
| ENT-03 | Guion de demo de 5 minutos y ensayo | Producto | MVP | v1.0 | REL-02 |
| ENT-04 | Video de respaldo de la demo | Producto | MVP | v1.0 | ENT-03 |
| ENT-05 | Pitch y modelo de negocio | Producto | MVP | v1.0 | ENT-03 |

### Extras

| Clave | Issue | Squad | Prioridad | Hito | Depende de |
|---|---|---|---|---|---|
| EXT-01 | Eco-wallet: saldo, puntos y canje | Backend | Extra | v1.0 | COM-05 |
| EXT-02 | Eco-wallet en la cuenta y el checkout | Frontend | Extra | v1.0 | EXT-01 |
| EXT-03 | Modo comparativo | Frontend | Extra | v1.0 | CAT-05 |
| EXT-04 | Modo oscuro y huella de la web | Frontend | Extra | v1.0 | UI-07 |
| EXT-05 | Consejos del Eco-Copilot para la marca | Backend | Extra | v1.0 | MAR-03, COP-03 |
| EXT-06 | Panel de administración: marcas y materiales | Frontend | Extra | v1.0 | CUE-02 |
| EXT-07 | Reportes de impacto en CSV y PDF | Backend | Extra | v1.0 | MAR-03 |
| EXT-08 | Chips por pantalla y tarjeta de carrito propuesto | Frontend | Extra | v1.0 | COP-05, COP-07 |

## 10. Cómo se mantiene

- El backlog se revisa en la planificación semanal: se reordena, se parte lo grande y se mueve a **Ready** lo que cumple la Definición de Listo.
- Los issues nuevos salen de las plantillas, con criterios de aceptación y squad.
- Si una decisión pendiente se cierra, se actualiza el ADR y se quitan las etiquetas `decision-pendiente` de los issues que dependían de ella.
- Cuando algo cambia el alcance, se actualiza primero [`VISION_Y_PROPUESTA_DE_VALOR.md`](../producto/VISION_Y_PROPUESTA_DE_VALOR.md) y después este backlog.
