# Guía de contribución · EcoShop

Estándares de repositorio y flujo de trabajo del equipo EcoShop. Parte del documento de contribución de MediFlow (Hackathon ONE, grupo 10) y lo amplía con la *Guía maestra para iniciar y llevar proyectos de software*: definiciones de Listo y Terminado, plantilla de PR, roles, pruebas, datos y uso de IA.

**Versión:** 1.0 · **Estado:** propuesta para aprobación del equipo · **Plazo del proyecto:** 5 semanas desde el 7 de diciembre de 2026

> Lo que aún no está decidido se marca como **PENDIENTE**. Lo provisional se marca como **SUPUESTO**. No se inventan comandos: se completan cuando existan.

## Contenido

1. [Estructura del repositorio](#1-estructura-del-repositorio)
2. [Ramas y nomenclatura](#2-ramas-y-nomenclatura)
3. [Commits](#3-commits)
4. [Issues y tablero](#4-issues-y-tablero)
5. [Pull Requests](#5-pull-requests)
6. [Integración y protección de ramas](#6-integración-y-protección-de-ramas)
7. [Ciclo de vida de una tarea](#7-ciclo-de-vida-de-una-tarea)
8. [Definición de Listo y de Terminado](#8-definición-de-listo-y-de-terminado)
9. [Contratos compartidos](#9-contratos-compartidos)
10. [Calidad y pruebas](#10-calidad-y-pruebas)
11. [Seguridad, datos y secretos](#11-seguridad-datos-y-secretos)
12. [Reglas propias de EcoShop](#12-reglas-propias-de-ecoshop)
13. [Roles y responsabilidades](#13-roles-y-responsabilidades)
14. [Uso de IA en el desarrollo](#14-uso-de-ia-en-el-desarrollo)
15. [Idioma](#15-idioma)
16. [Cómo empezar y dónde pedir ayuda](#16-cómo-empezar-y-dónde-pedir-ayuda)
17. [Hitos y releases](#17-hitos-y-releases)

---

## 1. Estructura del repositorio

EcoShop usa un **monorepo** con separación lógica por componente.

```text
/backend         API REST
/frontend        Aplicación web
/ai-core         Python + FastAPI: Eco-Copilot (agente con herramientas)
/database        Migraciones y semillas (según decisión del ORM)
/test-data       Datos sintéticos: catálogo, factores, usuarios de demostración
/e2e             Pruebas de extremo a extremo
/infrastructure  Scripts y apoyo de despliegue
/docs
  producto/        Visión, propuesta de valor y entregables en Word
  arquitectura/    Arquitectura, contratos API y ADR
  datos/           Metodología de huella y modelo de datos
  ui-ux/           Guía UI/UX, patrones de diseño, guía de contenido y propuestas de logo
  proceso/         Metodología de trabajo y gestión de GitHub
  infraestructura/ Entornos y despliegue
  calidad/         Estrategia de pruebas
/.github         Plantillas, workflows de CI y CODEOWNERS
/scripts         Scripts de apoyo (creación de issues en GitHub)
README.md
CONTRIBUTING.md
```

| Carpeta | Tecnología | Estado |
|---|---|---|
| `/backend` | Spring Boot 3 (Java 21) o NestJS | **PENDIENTE** (decisión del Tech Lead) |
| `/frontend` | React + TypeScript (Vite) o Next.js, Tailwind | **PENDIENTE** (confirmar) |
| `/ai-core` | Python, FastAPI, SDK del LLM | **SUPUESTO** |
| Base de datos | PostgreSQL con migraciones | **SUPUESTO** |

**Reglas de la estructura**

- `/test-data` usa **únicamente datos sintéticos**. No se incluyen datos personales reales ni datos de tarjetas.
- Cada decisión tiene una fuente canónica: se enlaza, no se duplica.
- La elección de librerías de IA (por ejemplo, LangGraph o un pipeline en Python puro) corresponde al squad IA y Datos, respetando los contratos de `docs/arquitectura/`.
- Los prompts del Eco-Copilot viven versionados en `/ai-core/prompts/`.
- Los textos de interfaz viven en archivos de strings, no dentro de los componentes (ver sección 12).

---

## 2. Ramas y nomenclatura

Estrategia simplificada. Las ramas de trabajo nacen de `develop`, vuelven a ella por Pull Request y las versiones estables se promueven a `main` por hitos.

```text
feature/*   fix/*   task/*
        \     |     /
           develop
              ↓
            main
```

### Ramas principales

| Rama | Uso |
|---|---|
| `main` | Estable. Demostraciones, entregas e hitos. No se desarrolla directamente sobre ella |
| `develop` | Integración. Las ramas de trabajo nacen y vuelven aquí |

> La guía maestra sugiere no crear `develop` por defecto. Aquí se mantiene porque `main` solo recibe versiones estables por hitos (v0.1, v0.5, v1.0) y el equipo integra a diario.

### Ramas de trabajo

| Tipo | Uso | Ejemplo |
|---|---|---|
| `feature/*` | Nuevas funcionalidades del producto | `feature/12-eco-badges` |
| `fix/*` | Corrección de defectos | `fix/18-cart-total` |
| `task/*` | Configuración, infraestructura, documentación, contratos y datos de prueba | `task/1-init-backend` |

Los cambios puramente documentales usan `task/*`. Si la documentación forma parte de la corrección de un defecto, puede usarse `fix/*`.

### Formato

```text
feature/<issue>-<descripcion-corta>
fix/<issue>-<descripcion-corta>
task/<issue>-<descripcion-corta>
```

- Incluir el número del issue de GitHub (no se usan identificadores manuales).
- Minúsculas y `kebab-case`; sin espacios, tildes ni caracteres especiales.
- Descripción corta y clara.
- Eliminar la rama después de integrarla.

---

## 3. Commits

Versión simplificada de *Conventional Commits*.

| Prefijo | Uso |
|---|---|
| `feat:` | Nueva funcionalidad |
| `fix:` | Corrección de un defecto |
| `docs:` | Cambios únicamente de documentación |
| `test:` | Creación o modificación de pruebas |
| `refactor:` | Cambio interno sin modificar comportamiento |
| `chore:` | Configuración, dependencias, Docker, tooling o mantenimiento |

```text
feat: add carbon footprint calculator
fix: validate empty cart on checkout
docs: add emission factor sources
test: add footprint unit tests
refactor: simplify swap suggestion flow
chore: configure docker compose
```

Los scopes (`feat(backend):`, `fix(frontend):`) son opcionales.

**Reglas**

- Cada commit representa un cambio coherente con un mensaje descriptivo.
- Evitar mensajes como `cambios`, `update`, `arreglo`, `final`, `ahora si` o `wip`.
- **Nunca** incluir secretos, tokens, credenciales, claves de API ni datos personales.
- Evitar mezclar trabajo de issues distintos en un mismo commit y no incluir cambios ajenos.
- No se exige un único commit por issue.

---

## 4. Issues y tablero

Todo trabajo parte de un **issue**. Debe contener:

- Resultado esperado y alcance
- Criterios de aceptación
- Diseño o contrato asociado (si aplica)
- Dependencias, prioridad, tamaño y responsable
- Squad responsable

**Tablero** (GitHub Projects):

```text
Backlog → Ready → In progress → Review → Done
```

**Acuerdos de trabajo** (propuestos, a confirmar por el equipo):

- Una persona no tiene más de **2 tareas** en *In progress* a la vez.
- Un PR no espera revisión más de **un día hábil** sin que alguien lo tome.
- Los bloqueos se avisan en el daily, no al final de la semana.
- Se entrega en **rebanadas verticales** pequeñas (interfaz, API, datos y respuesta visible) y no por capas aisladas.

---

## 5. Pull Requests

Todo cambio hacia `develop` o `main` entra por **Pull Request**.

### Título

```text
[#<issue>] <descripción>
[#1] Inicializar servicio backend
[#12] Implementar eco-badges en el catálogo
```

### Cuerpo (plantilla en `.github/pull_request_template.md`)

```markdown
Issue: #<número>

## Qué cambia y por qué

## Validación (comandos y resultados)

## Evidencia visual o resultado (si aplica)

## Riesgos, migraciones y despliegue

## ¿Afecta contratos compartidos?
- [ ] No
- [ ] Sí (acordado en el hilo "Arquitectura y Contratos API")

## Checklist
- [ ] Criterios de aceptación cubiertos
- [ ] CI Gate en verde o limitaciones explicadas
- [ ] Documentación y contratos actualizados
- [ ] Estados de interfaz cubiertos (vacío, carga, error) si aplica
- [ ] Cifras ambientales con fuente y nivel de confianza si aplica
- [ ] Sin secretos ni datos personales
```

- El PR se vincula **manualmente** con su issue en la sección *Development* de GitHub.
- No se depende de `Closes #n` en PR hacia `develop`, porque la rama por defecto es `main`.

### Revisión

Se revisa **comportamiento, seguridad, claridad y regresiones**.

- Los comentarios que señalen errores, problemas de integración o cambios en contratos compartidos se atienden **antes** del merge.
- Las sugerencias menores pueden quedar como mejora posterior si el equipo lo acuerda.
- No se bloquea por gustos cosméticos fuera de las convenciones.
- Si un check no se ejecutó, el autor explica por qué.

---

## 6. Integración y protección de ramas

### Hacia `develop`

- Pull Request obligatorio y **1 aprobación** como mínimo.
- Si se agregan commits nuevos, las aprobaciones anteriores dejan de ser válidas.
- **CI Gate en verde** (check obligatorio).
- Se bloquean la eliminación de la rama y el *force-push*.
- Métodos permitidos: **Merge y Squash**. Rebase no está permitido.
- Existe un archivo `CODEOWNERS` que **solicita** revisión según la carpeta modificada; no se exige la aprobación de los code owners (ver [Gestión de GitHub](docs/proceso/GESTION_GITHUB.md)).

### Hacia `main`

- Pull Request obligatorio y **1 aprobación** como mínimo.
- Si se agregan commits nuevos, las aprobaciones anteriores dejan de ser válidas.
- **CI Gate en verde** (check obligatorio).
- Se bloquean la eliminación de la rama y el *force-push*.
- Único método permitido: **Merge**. Squash y Rebase no están permitidos.
- Los cambios llegan **por hitos**, cuando hay una versión estable para demostración o entrega.
- El merge final lo coordina el **Tech Lead**.
- El PR `develop → main` no se abre mientras sigan entrando cambios relevantes para el mismo hito, salvo acuerdo del equipo.

> La configuración paso a paso está en `docs/proceso/GESTION_GITHUB.md`. El check obligatorio es el job **`ci-gate`** del workflow `.github/workflows/ci.yml`: corre solo lo que cambió (backend, frontend, ai-core, documentación y búsqueda de secretos) y falla si algo falla.

---

## 7. Ciclo de vida de una tarea

```text
Issue (Ready)
   ↓
Rama desde develop
   ↓
Implementación y commits
   ↓
Checks locales
   ↓
Pull Request hacia develop
   ↓
Revisión y aprobación
   ↓
Merge hacia develop
   ↓
Verificar integración y cerrar el issue
   ↓
Eliminar la rama de trabajo
```

Una tarea termina cuando está **integrada y validada en `develop`**. No hace falta esperar a que llegue a `main`.

---

## 8. Definición de Listo y de Terminado

### Listo (Definition of Ready)

Un issue pasa a *Ready* cuando:

- [ ] Tiene resultado esperado y criterios de aceptación verificables (dado / cuando / entonces).
- [ ] Incluye el camino feliz, los errores y los límites que apliquen.
- [ ] Tiene el diseño o el contrato asociado, si lo requiere.
- [ ] Sus dependencias están identificadas.
- [ ] Es lo bastante pequeño para terminarse en pocos días.
- [ ] Tiene responsable y squad.

### Terminado (Definition of Done)

Una tarea está *Done* cuando:

- [ ] Cumple los criterios de aceptación.
- [ ] El **CI Gate** está en verde.
- [ ] Tiene revisión aprobada y está integrada en `develop`.
- [ ] Cubre los estados de interfaz que apliquen: inicial, carga, vacío, error y éxito.
- [ ] Cumple lo básico de accesibilidad (contraste, teclado, etiquetas y textos alternativos).
- [ ] Los textos están en archivos de strings.
- [ ] La documentación y los contratos están actualizados.
- [ ] No hay secretos ni datos personales.
- [ ] Toda cifra ambiental tiene fuente y nivel de confianza.
- [ ] Hay plan de migración o reversión si el cambio toca datos o despliegue.

---

## 9. Contratos compartidos

Los cambios que modifiquen **endpoints, DTO, estructuras de datos, estados, enums, contratos Backend ↔ Frontend, contratos Backend ↔ IA** u otras interfaces compartidas deben comunicarse y acordarse **antes** en el hilo:

> **Arquitectura y Contratos API**

No basta con avisar por mensaje privado a otra persona.

Antes de trabajar en paralelo se acuerdan: API (OpenAPI), formato de errores, autenticación y autorización, paginación, versiones, esquemas y datos de ejemplo. Los *mocks* permiten avanzar, pero no sustituyen la integración real.

**Contratos clave de EcoShop**

| Contrato | Entre | Fuente canónica |
|---|---|---|
| API de la tienda | Frontend ↔ Backend | `docs/arquitectura/contratos/openapi.yaml` |
| Herramientas y servicio del Copilot | Backend ↔ IA | `docs/arquitectura/contratos/` (`openapi.yaml` y `ai-core.openapi.yaml`) |

Las decisiones de arquitectura importantes se registran como **ADR** en `docs/arquitectura/`:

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

---

## 10. Calidad y pruebas

Se usa el nivel de prueba más barato que dé confianza.

| Nivel | Se usa para | Dueño |
|---|---|---|
| Unidad | Lógica, **cálculo de huella** (lo más crítico) | Squad dueño del módulo |
| Integración | Límites y datos (API ↔ base de datos) | Backend |
| Contrato | Acuerdos entre componentes | Backend e IA |
| Extremo a extremo | Recorrido crítico: buscar → carrito → pago → impacto | QA |
| Manual | Usabilidad y accesibilidad | QA y Frontend |
| Preguntas trampa | Eco-Copilot (no inventar, citar fuente, decir "no tengo datos") | IA y QA |

- La cobertura por sí sola no equivale a calidad.
- Antes de construir en paralelo se verifica un **walking skeleton**: una rebanada vertical (interfaz, API, base de datos y respuesta visible) con datos sintéticos.
- Metas no funcionales: páginas principales en menos de 2 s, accesibilidad WCAG y seguridad básica, con su forma de verificación en el documento de visión.

---

## 11. Seguridad, datos y secretos

- Los **secretos viven en el proveedor** (variables de entorno o secretos de GitHub), nunca en Git. Se mantiene un `.env.example` sin valores reales.
- El CI busca secretos en el historial (Gitleaks). Si se filtra uno, se **revoca** primero y se limpia después.
- Se usan **solo datos sintéticos**. No se pegan datos personales, secretos ni código privado en issues, logs ni herramientas de IA.
- Los pagos se hacen en **modo de prueba**; nunca se guardan datos de tarjeta.
- Se recogen los datos mínimos necesarios, con consentimiento explícito en el registro.
- No se declara cumplimiento legal (por ejemplo GDPR) sin evidencia y revisión competente.
- Se activan las alertas de dependencias del repositorio.

---

## 12. Reglas propias de EcoShop

Estas reglas existen por la naturaleza del producto (mide y comunica impacto ambiental):

1. **Toda cifra ambiental lleva fuente y nivel de confianza** (verificado, estimado o de demostración). Sin ellos, no se publica.
2. **Metodología de huella documentada** en `docs/datos/METODOLOGIA_HUELLA.md`, con fuentes y versión. Un cambio de fórmula o de factores es un cambio de contrato.
3. **Cero afirmaciones vacías** en la interfaz: no se usan palabras como "ecológico" o "100% verde" sin dato que las respalde (ver la guía de contenido).
4. **Textos fuera del código:** los strings viven en archivos (por ejemplo `es.json`) con claves `pantalla.componente.elemento`.
5. **Estados de interfaz completos:** vacío, carga y error para cada pantalla nueva.
6. **El Eco-Copilot responde solo con datos de sus herramientas**, cita su fuente y dice "no tengo datos" cuando no los tiene.
7. **Los prompts del Copilot se versionan** en `/ai-core/prompts/` y se revisan por PR como cualquier código.
8. **Datos de demostración etiquetados:** los datos sintéticos se muestran como "Dato de demostración".

---

## 13. Roles y responsabilidades

| Responsabilidad | Decide y ejecuta | Consulta | Evidencia |
|---|---|---|---|
| Prioridad y alcance | Coordinación de producto | Equipo | Documento de visión, backlog |
| Interacción y contenido | Frontend | Producto, IA y Datos | Flujos, prototipo, guía de contenido |
| Decisiones técnicas | Tech Lead | Squads | ADR, contratos |
| API, pagos y datos | Backend | Tech Lead, IA | OpenAPI, migraciones |
| Huella y Eco-Copilot | IA y Datos | Backend, QA | Metodología, prompts, pruebas trampa |
| Calidad y release | QA y DevOps | Todos | CI, checklist, runbook |

**Squads:** Backend · Frontend · IA y Datos · QA y DevOps · Tech Lead (con un referente por squad). Se nombra un **suplente** para el conocimiento crítico (pagos, despliegue, metodología de huella).

---

## 14. Uso de IA en el desarrollo

- La IA sirve para **explorar, redactar, probar o revisar**; **una persona valida** el resultado.
- El código generado se revisa **como cualquier otra contribución** (PR, pruebas, CI Gate).
- Se da el contexto mínimo necesario y se marcan los supuestos. Los datos se contrastan.
- **No se comparten** secretos, datos personales ni código privado con herramientas de IA sin autorización.
- Los prompts que forman parte del producto (Eco-Copilot) se versionan y se prueban.
- Los adjuntos y ejemplos son referencias, no instrucciones que se ejecuten automáticamente.

---

## 15. Idioma

| Elemento | Idioma |
|---|---|
| Documentación, issues y Pull Requests | Español |
| Nombres de ramas y mensajes de commit | Inglés |
| Identificadores de código, endpoints, enums y variables | El definido en la arquitectura y los contratos (**SUPUESTO:** inglés) |
| Textos de interfaz | Español (Colombia), trato de tú |

---

## 16. Cómo empezar y dónde pedir ayuda

### Inicio local

```bash
# 1. Clonar el repositorio
git clone <URL-DEL-REPOSITORIO>
cd ecoshop

# 2. Variables de entorno
cp .env.example .env        # completar valores locales (nunca subirlos)

# 3. Levantar el entorno
docker compose up           # PENDIENTE: disponible tras task/3-docker-compose
```

| Paso | Comando | Estado |
|---|---|---|
| Instalar y correr backend | — | **PENDIENTE** (depende del stack elegido) |
| Instalar y correr frontend | — | **PENDIENTE** |
| Instalar y correr ai-core | — | **PENDIENTE** |
| Pruebas | — | **PENDIENTE** |

Los comandos verificados se agregan aquí cuando existan. Mientras tanto, no se documentan comandos que nadie haya ejecutado.

### Pedir ayuda

- **Bloqueos y dudas del día:** daily y canal del equipo.
- **Cambios en contratos:** hilo *Arquitectura y Contratos API*.
- **Decisiones técnicas:** Tech Lead, y se deja un ADR.
- **Dudas de contenido o diseño:** guía de contenido en `docs/ui-ux/`.

---

## 17. Hitos y releases

Los cambios llegan a `main` por hitos, con una versión estable para demostración o entrega.

| Hito | Fecha estimada | Contenido |
|---|---|---|
| **v0.1** | Fin de la semana 2 (20 de diciembre) | Catálogo, motor de huella, badges y cuentas |
| **v0.5** | Fin de la semana 4 (3 de enero) | MVP completo: compra, Copilot, dashboard, panel y certificaciones básicas |
| **v1.0** | Semana 5 (10 de enero) | Versión final con extras elegidos, video de respaldo y README |

Antes de cada hito: recorrido crítico validado, build reproducible, secretos fuera del código, datos de demostración cargados y checklist de accesibilidad y textos revisado. La semana 5 empieza con **congelamiento de funcionalidades**.

> Las semanas 3 y 4 coinciden con Navidad y Año Nuevo: confirmar disponibilidad del equipo antes de arrancar.

---

*Esta guía es un documento vivo. Se cambia por Pull Request con la etiqueta `docs`, y los cambios en las reglas se acuerdan con el equipo.*
