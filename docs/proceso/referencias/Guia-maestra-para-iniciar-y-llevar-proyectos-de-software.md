# Guía maestra para iniciar y llevar proyectos de software

Guía reutilizable desde una idea hasta su primera versión operativa y aprendizaje posterior. No presupone stack, metodología ni tamaño de equipo. Usa las fases en orden, adapta las plantillas y marca lo desconocido como PENDIENTE y lo provisional como SUPUESTO. En proyectos pequeños puedes reducir documentos, pero no omitir decisiones importantes.

## Mapa del ciclo

| Fase | Pregunta | Resultado mínimo |
|---|---|---|
| 0. Encargo | ¿Vale la pena y bajo qué límites? | Ficha y decisión de continuar |
| 1. Descubrimiento | ¿Para quién y qué evidencia existe? | Brief, usuarios, hipótesis y riesgos |
| 2. MVP | ¿Cuál es la menor solución útil que permite aprender? | Alcance, recorrido, historias y métricas |
| 3. Experiencia | ¿Qué ve, entiende y hace el usuario? | Pantallas, prototipo, contenido y sistema visual |
| 4. Arquitectura | ¿Cómo se construye, protege y opera? | Arquitectura, datos, contratos y calidad |
| 5. Equipo y repo | ¿Cómo colaboramos con seguridad? | Repositorio, tablero, roles y reglas |
| 6. Construcción | ¿Cómo integramos valor de forma segura? | Incrementos revisables y despliegues |
| 7. Aprendizaje | ¿Funciona y qué cambiaremos? | Release, observabilidad y decisiones |

**Puertas de decisión:** antes de construir, define problema y usuario; antes de implementar flujos críticos, define pantallas, estados y criterios; antes de publicar, prepara privacidad, seguridad, operación y reversión en proporción al riesgo.

## Fase 0: encargo y viabilidad

### Ficha inicial

```text
Nombre provisional:
Responsable / sponsor:
Problema observado y personas afectadas:
Solución imaginada (si existe):
Resultado buscado:
Fecha objetivo y motivo:
Equipo y disponibilidad real:
Presupuesto e infraestructura:
Restricciones técnicas, legales o académicas:
Datos y sensibilidad:
Dependencias:
SUPUESTOS:
PENDIENTES:
```

Evalúa valor, factibilidad, viabilidad operativa y riesgo. Registra evidencia y límites, no solo una puntuación. Decide continuar, probar una incertidumbre técnica, reducir el alcance o detener. Una prueba técnica no equivale a producto listo para usuarios. Para salud, pagos, menores, datos sensibles o decisiones de alto impacto, incorpora revisión especializada temprano.

Haz un premortem: “Pasaron seis meses y fracasamos, ¿por qué?”. Registra riesgos, probabilidad, impacto, señal temprana, prevención, respuesta y responsable.

## Fase 1: descubrimiento

### Plantilla de brief

```markdown
# Brief
## Problema y consecuencia
## Evidencia (fuente, fecha y límites)
## Usuarios, contexto y necesidades
## Propuesta de valor
## Objetivos y métricas (línea base, objetivo, plazo, fuente, responsable)
## Alcance inicial / Fuera de alcance
## Restricciones y dependencias
## Supuestos / Preguntas abiertas
## Riesgos
## Decisión y fecha de revisión
```

Usa entrevistas, observación, datos disponibles o una prueba según la incertidumbre. Pregunta por una experiencia reciente, no solo opiniones hipotéticas. No presentes una muestra pequeña como representativa. Distingue outputs (lo construido) de outcomes (cambio para la persona o el negocio). Si no hay línea base, define cómo medirla; no inventes metas.

### Hipótesis

```text
Creemos que [segmento] tiene [problema] porque [evidencia].
Si ofrecemos [intervención], esperamos [cambio observable] en [contexto/plazo].
Lo mediremos con [métrica/fuente]. La hipótesis gana apoyo si [umbral justificado].
La mayor incertidumbre es [X]; la prueba más barata es [Y].
```

## Fase 2: MVP y requisitos

El MVP es el incremento más pequeño que entrega valor suficiente y permite aprender sobre una hipótesis. No significa producto descuidado ni todas las funciones en pequeño. Puede ser una prueba manual, servicio limitado o software.

Lista capacidades candidatas y prioriza con MoSCoW o impacto/esfuerzo. Para cada Must escribe el motivo y la evidencia. Si no cabe en la capacidad real, recorta alcance antes de eliminar pruebas o accesibilidad.

| Capacidad | Usuario/resultado | Prioridad | Esfuerzo | Dependencias | Razón | Fuera porque… |
|---|---|---|---|---|---|---|

Describe el recorrido principal y crea un walking skeleton: una rebanada vertical que atraviese interfaz, API, persistencia y respuesta visible, aunque use datos sintéticos. Esto expone pronto problemas de contratos y despliegue.

### Historia comprobable

```text
US-01 — [resultado]
Como [rol], quiero [acción], para [beneficio].
Criterios:
- Dado [contexto], cuando [acción], entonces [resultado verificable].
- Error: [resultado esperado y recuperación].
- Límite, permiso o estado: [...].
Prioridad / dependencias / pantalla asociada:
```

Cada historia debe ser entendible, estimable y pequeña. Cubre camino feliz, errores, límites, permisos y estados vacíos/carga que apliquen. Los criterios describen comportamiento, no decisiones técnicas prematuras.

Para cada métrica define evento, población, ventana, fuente, dueño, línea base y límites de interpretación. Combina resultado con señales de calidad para no optimizar una cifra dañando la experiencia.

## Fase 3: UX, pantallas, marca y contenido

### De historias a pantallas

1. Dibuja navegación, roles y permisos.
2. Para cada historia enumera tareas, decisiones, entradas y errores.
3. Haz inventario de pantallas; cada una tiene una intención y acción principal.
4. Define estados relevantes: inicial, carga, contenido, vacío, error, éxito, sin conexión, sin permiso o datos parciales.
5. Prioriza el flujo de mayor valor y riesgo; crea wireframes y prototipo.
6. Prueba tareas con usuarios o revisores que no diseñaron la solución y corrige.
7. Vincula pantalla, historia, criterio de aceptación y métrica.

| Pantalla | Usuario/objetivo | Entrada | Acción principal | Estados/errores | Historia | Métrica |
|---|---|---|---|---|---|---|

### Patrones UX

Elige patrones según tarea, plataforma y contexto, no por moda. Considera navegación reconocible, divulgación progresiva, prevención y recuperación de errores, confirmación en acciones destructivas, validación cercana al campo y consistencia. En móvil considera teclado, conectividad, área táctil y uso con una mano. Para cada patrón registra el problema que resuelve y sus casos límite.

Revisa teclado, foco, lector de pantalla, contraste, zoom y mensajes. El color no debe ser el único indicador. Un prototipo prueba comprensión e interacción; no prueba integraciones ni arquitectura.

### Sistema visual

- **Logo:** propósito, versiones, área segura, tamaños mínimos, usos prohibidos y licencias. El logo no reemplaza el nombre accesible.
- **Paleta:** tokens semánticos para texto, fondo, acción, borde, éxito, aviso y error; combinaciones y contraste verificados en estados reales.
- **Tipografía:** familia, pesos, escala, interlineado, fallback, licencias y legibilidad en dispositivos previstos.
- **Layout:** escala de espaciado, grid, contenedores, breakpoints y densidad.
- **Componentes:** botones, campos, navegación, tarjetas, diálogos, tablas y alertas, con variantes y estados.
- **Iconos, imágenes y movimiento:** estilo, licencia, texto alternativo y opción de movimiento reducido.

Centraliza decisiones en tokens/variables y DESIGN.md o una librería. Empieza con lo reutilizable que el proyecto necesita; no construyas un sistema de diseño desproporcionado.

### Voz, tono, voice chart y tone map

La **voz** es personalidad estable; el **tono** se ajusta al momento, emoción, tarea y riesgo. Define de tres a cinco atributos accionables con contrapunto. El **voice chart** traduce cada atributo a “sí hacemos / evitamos / ejemplo”. El **tone map** relaciona pantalla/estado, necesidad emocional, tono, información prioritaria y ejemplo.

| Atributo | Significa | Sí | Evitamos |
|---|---|---|---|
| [claro] | [explica primero el resultado] | [“No se guardó. Intenta otra vez.”] | [culpar o esconder el error] |

| Momento/estado | Necesidad | Tono | Información y acción | Ejemplo |
|---|---|---|---|---|

Define audiencia, idioma y variante regional, tratamiento (tú/usted), nivel de lectura, inclusividad, humor permitido, términos del glosario y afirmaciones que exigen evidencia. No copies automáticamente la voz o reglas de otra marca.

### Modelo de contenido y UX writing

Define tipos de contenido, campos, obligatoriedad, límites, taxonomías, relaciones, responsable y vigencia. Para textos de interfaz define clave, contexto, variantes, variables, plurales, localización y accesibilidad. Si requiere localización/revisión editorial, mantén strings fuera de componentes.

Usa botones con verbo y objeto; errores que expliquen qué pasó y cómo recuperarse; títulos que describan la tarea; formatos locales de fecha, número y moneda. No prometas algo que el sistema no garantiza. Cifras sensibles deben tener fuente y certeza visibles.

## Fase 4: arquitectura, datos y calidad

Registra sistemas externos, límites de confianza, componentes, almacenamiento y flujos de datos. Diagrama de contexto y, si aporta, contenedores/secuencia. Explica decisiones, no dibujes por cumplir.

Un monolito modular suele reducir carga operativa inicial; servicios separados se justifican por límites reales de despliegue, escala, equipo o aislamiento. Documenta qué pospones y qué señal haría revisar la decisión.

Antes de trabajo paralelo acuerda API/eventos, errores, autenticación/autorización, paginación, versiones, esquemas, datos de ejemplo y responsables. Usa OpenAPI/JSON Schema/Protobuf si encaja; mocks y datos sintéticos permiten avanzar, pero no sustituyen integración real.

Inventaría datos: propósito, fuente, sensibilidad, acceso, retención, eliminación, cifrado, copias y entorno. Recoge lo mínimo. No pegues datos personales, secretos ni código privado en IA, issues o logs sin controles. Define datos sintéticos. Confirma jurisdicción y revisión competente para obligaciones legales; no declares cumplimiento sin evidencia.

Define metas y pruebas para los requisitos no funcionales relevantes: seguridad, rendimiento, disponibilidad, accesibilidad, compatibilidad, observabilidad, recuperación, mantenibilidad y costo. Si el umbral se desconoce, planifica medirlo.

Usa patrones para problemas observados: separar dominio y transporte si facilita cambios/pruebas, adaptadores para dependencias volátiles, eventos si el desacoplamiento compensa su operación. Evita microservicios prematuros, abstracciones sin casos de uso y patrones por nombre.

### ADR

```markdown
# ADR-001: [decisión]
Estado: propuesta | aceptada | reemplazada
Fecha:
## Contexto y restricciones
## Opciones y trade-offs
## Decisión y motivo
## Consecuencias y riesgos
## Señal para revisar
```

### Pruebas

Usa el nivel más barato que dé confianza: unidad para lógica; integración para límites/datos; contrato para acuerdos entre componentes; extremo a extremo para recorridos críticos; pruebas manuales para usabilidad/accesibilidad. Define dueño y qué bloquea merge. Cobertura no equivale por sí sola a calidad.

## Fase 5: repositorio y colaboración

### Creación y configuración

1. Decide organización, nombre, visibilidad, licencia y propietarios.
2. Inicializa README, .gitignore adecuado y licencia si corresponde.
3. Define rama predeterminada y estrategia adecuada al flujo.
4. Añade estructura acorde al stack, sin carpetas vacías obligatorias.
5. Añade CONTRIBUTING.md, plantillas de Issue/PR, CODEOWNERS si hay ownership claro y AGENTS.md si se usan agentes.
6. Configura CI para formato/lint, pruebas, build y seguridad aplicable.
7. Protege rama estable con PR y checks; no bloquees al único colaborador sin alternativa.
8. Guarda secretos en el proveedor, nunca en Git; habilita alertas de dependencias si están disponibles.
9. Abre un PR pequeño para verificar el flujo.

```text
README.md
CONTRIBUTING.md
AGENTS.md (si se usan agentes)
docs/product/       brief, alcance, historias
docs/design/        flujos, pantallas, sistema visual y contenido
docs/architecture/  diagramas, contratos, ADR
docs/operations/    despliegue, monitoreo y recuperación
.github/            plantillas y workflows
src/ y tests/       según el stack
```

README explica propósito, estado, requisitos, inicio local, configuración segura, pruebas y enlaces. Cada decisión tiene una fuente canónica; enlaza en vez de duplicar.

### Ramas, commits y PR

Para equipos pequeños, rama estable protegida más ramas cortas por tarea suelen bastar. Convención posible: feat/, fix/, docs/, chore/, vinculada a issue, por ejemplo feat/42-inicio-sesion. Integra por PR, sincroniza temprano y elimina ramas fusionadas. No crees develop por defecto; úsala si el flujo de releases lo necesita. Conventional Commits es una opción, no requisito universal. Nunca incluyas secretos ni cambios ajenos.

Issue: resultado, alcance, criterios, diseño/contrato, dependencias, prioridad, tamaño y responsable. Tablero sencillo: Backlog → Ready → In progress → Review → Done. Define Ready y Done, limita WIP y revisa bloqueos. Kanban o iteraciones Scrum son mecanismos de coordinación; elige según incertidumbre y necesidad de sincronizar.

### Roles y squads

Asigna responsabilidades, no títulos ceremoniales. Cubre prioridad/producto, diseño/investigación, arquitectura/implementación, calidad/seguridad/operación. Una persona puede cubrir varias. En equipos mayores, organiza squads por resultado o flujo y acuerda interfaces entre ellos. Nombra suplentes de conocimiento crítico.

| Responsabilidad | Decide/ejecuta | Consulta | Evidencia |
|---|---|---|---|
| Prioridad y alcance | [rol] | [equipo/usuarios] | Brief, backlog |
| Interacción y contenido | | | Flujos, prototipo |
| Decisiones técnicas | | | ADR, contratos |
| Calidad y release | | | CI, checklist, runbook |

CONTRIBUTING.md explica instalación, comandos reales, ramas, commits, PR, revisión y ayuda. Definition of Done puede exigir criterios, revisión, checks pertinentes, estados UX/accesibilidad, docs/telemetría actualizadas, ausencia de secretos y plan de migración/reversión según el cambio.

### Plantilla de PR

```markdown
## Qué cambia y por qué
## Issue / objetivo
## Validación (comandos y resultados)
## Evidencia visual/resultado (si aplica)
## Riesgos, migraciones y despliegue
## Checklist
- [ ] Criterios cubiertos
- [ ] Checks ejecutados o limitaciones explicadas
- [ ] Documentación/contratos actualizados
- [ ] Sin secretos ni datos personales
```

Revisa comportamiento, seguridad, claridad y regresiones. No bloquees por gustos cosméticos fuera de convenciones. Explica checks no ejecutados.

## Herramientas y uso de IA

Elige una herramienta principal por función: hosting Git con PR/CI, backlog integrado, herramienta de diseño/prototipo, IDE del stack, automatización, comunicación y observabilidad. Decide por permisos, costo, exportación, accesibilidad, retención y continuidad. Evita fuentes duplicadas. Las herramientas citadas en los documentos de referencia son opciones, no requisitos ni garantías de vigencia.

Empieza con Kanban ligero si el trabajo cambia mucho; usa iteraciones con objetivo/demos cuando la coordinación lo requiera. Limita trabajo simultáneo y entrega verticalmente. Usa IA para explorar, redactar, probar o revisar; una persona valida resultados. Da contexto mínimo, marca supuestos y contrasta datos. Revisa código generado como cualquier contribución, y no compartas secretos ni datos protegidos sin autorización. Versiona prompts que formen parte mantenida del producto.

## Fase 6: ejecución incremental

1. Toma historia lista y confirma objetivo, criterios y diseño/contrato.
2. Crea rama corta desde la base acordada.
3. Implementa pieza vertical pequeña.
4. Ejecuta checks del repo y pruebas pertinentes.
5. Revisa diff, estados, accesibilidad, datos y errores.
6. Abre PR con evidencia y pide revisión adecuada.
7. Integra con checks/revisión completos y despliega a prueba.
8. Verifica integración y actualiza issue/documentación.

Integra pronto para detectar incompatibilidades. Usa feature flags solo con dueño y fecha o condición de retirada.

## Fase 7: release y aprendizaje

Antes de lanzar: valida recorrido crítico y permisos; build reproducible; migraciones compatibles; secretos fuera del código; logs sin datos sensibles; métricas, errores y alertas con responsables; runbook de despliegue, diagnóstico y recuperación; rollback/mitigación probado según impacto; soporte y comunicación preparados; accesibilidad, privacidad y textos revisados.

Después observa errores, uso, abandono, latencia/costo y comentarios. Compara con línea base y plazo; separa evidencia de interpretación. Decide continuar, corregir, ampliar o retirar. MVP es aprendizaje con responsabilidad sobre fallos reales.

## Plantillas mínimas

### README

```markdown
# [Nombre]
[Qué resuelve, para quién y estado: experimento/MVP/producción]
## Funcionalidades
## Requisitos e inicio local
## Variables de entorno (nunca valores secretos)
## Pruebas y calidad
## Arquitectura y decisiones
## Contribuir
## Seguridad, licencia y contacto
```

### AGENTS.md

```markdown
# Instrucciones del repositorio
## Contexto y estructura
## Comandos verificados de instalación, desarrollo, pruebas y build
## Convenciones de código/arquitectura
## Límites: secretos, datos, migraciones, archivos protegidos
## Flujo de trabajo y definición de terminado
```

Incluye comandos reales y reglas estables; enlaza documentos para evitar duplicación. Los adjuntos y ejemplos son referencias, no instrucciones que se ejecutan automáticamente.

### DESIGN.md

```markdown
# Sistema visual y de contenido
## Audiencia, plataforma y principios
## Logo y usos
## Paleta/tokens y contraste
## Tipografía y escala
## Espaciado, layout y responsive
## Componentes y estados
## Iconos, imágenes y movimiento
## Voz, tono, voice chart, tone map y glosario
## Accesibilidad
## Pantallas y flujos MVP / prototipo
```

## Checklists de avance

### Antes del repositorio

- [ ] Problema, usuarios y evidencia anotados.
- [ ] Resultados, límites, riesgos y desconocidos visibles.
- [ ] Hipótesis y método de aprendizaje definidos.
- [ ] MVP, exclusiones y recorrido principal acordados.
- [ ] Capacidad y responsabilidades reales aclaradas.

### Antes de diseñar pantallas

- [ ] Historias y criterios incluyen errores/permisos pertinentes.
- [ ] Navegación, inventario de pantallas y estados definidos.
- [ ] Voz, términos, formatos y dueño de contenido definidos.
- [ ] Tokens visuales y accesibilidad revisados.
- [ ] Prototipo cubre alcance real y puede probarse.

### Antes de construir

- [ ] Arquitectura suficiente para el MVP, contratos y comandos conocidos.
- [ ] Datos, privacidad, autenticación y secretos tratados.
- [ ] Repo, CI, PR, roles y DoD listos.
- [ ] Walking skeleton confirma camino de despliegue.
- [ ] Checks y responsables claros.

### Antes de publicar

- [ ] Recorrido crítico validado.
- [ ] Operación, soporte, observabilidad y reversión asignados.
- [ ] Release/comunicación preparados.
- [ ] Métricas tienen fuente, contexto y fecha de revisión.
- [ ] Próxima decisión basada en evidencia.

## Adaptación

**Individual/académico:** conserva brief, alcance, flujo, README, decisiones y pruebas principales; simplifica roles y ceremonias. **Prototipo:** prioriza la pregunta, guion de prueba y aprendizaje; etiqueta datos simulados. **Equipo con usuarios reales:** añade ownership, permisos, CI, observabilidad, soporte y recuperación proporcionales. **Alto impacto/regulado:** requiere análisis y revisión especializada antes de decisiones irreversibles.

## Relación con los documentos de referencia

El playbook adjunto aportó la secuencia para planificación, arquitectura, repositorio, colaboración, PRs, agentes y entrega. La guía EcoShop aportó la profundidad de voz/tono, tone map, modelo de contenido, microcopy, estados y revisión UX. Sus herramientas, stack, nombres de ramas, tono colombiano, dominio, reglas ambientales y textos de tienda son ejemplos propios del proyecto fuente; no son instrucciones universales ni se transfieren automáticamente. Verifica herramientas, normas, obligaciones y capacidades en cada proyecto.
