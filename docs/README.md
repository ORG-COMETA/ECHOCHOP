# Documentación de EcoShop

Un documento por área. Cada tema tiene **una sola fuente**: se enlaza, no se duplica. Los cambios se hacen por Pull Request.

| Carpeta | Documento | Para qué sirve | Dueño |
|---|---|---|---|
| `producto/` | [Visión y propuesta de valor](producto/VISION_Y_PROPUESTA_DE_VALOR.md) | Qué construimos, para quién y con qué alcance | Coordinación de producto |
| `arquitectura/` | [Arquitectura](arquitectura/ARQUITECTURA.md) · [Plantilla ADR](arquitectura/adr/ADR-000-plantilla.md) | Componentes y decisiones | Tech Lead |
| `arquitectura/contratos/` | [Contratos de API](arquitectura/contratos/README.md) · [openapi.yaml](arquitectura/contratos/openapi.yaml) · [ai-core.openapi.yaml](arquitectura/contratos/ai-core.openapi.yaml) | API de la tienda y del Eco-Copilot (v0.1, propuesta) | Tech Lead con Backend y Frontend |
| `datos/` | [Metodología de huella](datos/METODOLOGIA_HUELLA.md) · [Modelo de datos](datos/MODELO_DE_DATOS.md) | Cómo se calcula la huella y cómo se guardan los datos | IA y Datos |
| `ui-ux/` | [Guía UI/UX](ui-ux/GUIA_UI_UX.md) · [Patrones de diseño](ui-ux/PATRONES_DE_DISENO.md) · [Guía de contenido](ui-ux/GUIA_DE_CONTENIDO.md) | Flujos, sistema visual, patrones y voz | Frontend |
| `proceso/` | [Metodología de trabajo](proceso/METODOLOGIA_DE_TRABAJO.md) · [Gestión de GitHub](proceso/GESTION_GITHUB.md) | Cómo nos organizamos y cómo se configura el repo | Coordinación y Tech Lead |
| `infraestructura/` | [Infraestructura](infraestructura/INFRAESTRUCTURA.md) | Entornos, despliegue y operación | QA y DevOps |
| `calidad/` | [Estrategia de pruebas](calidad/ESTRATEGIA_DE_PRUEBAS.md) | Qué se prueba, cómo y cuándo | QA y DevOps |

Fuera de `docs/`: [`CONTRIBUTING.md`](../CONTRIBUTING.md) (cómo contribuir) y el `README.md` de cada módulo.

**Regla de oro:** si algo se repite en dos documentos, uno de los dos sobra.

## Entregables, referencias y documentos vivos

| Ubicación | Qué contiene |
|---|---|
| [`producto/entregables/`](producto/entregables/README.md) | Visión y propuesta de valor en Word (a color, neutra y en grises) |
| [`ui-ux/logo/`](ui-ux/logo/README.md) | Cuatro propuestas de logo en SVG, con símbolo, una tinta, fondo oscuro y versión horizontal |
| [`arquitectura/matriz-de-decisiones.md`](arquitectura/matriz-de-decisiones.md) | Matriz de decisiones del equipo (propuesta para votación) |
| [`arquitectura/matriz-de-decisiones-revision.md`](arquitectura/matriz-de-decisiones-revision.md) | Observaciones antes de votar |
| [`proceso/referencias/`](proceso/referencias/README.md) | Guía maestra de proyectos de software y estándares de MediFlow |
| [`proceso/BACKLOG_INICIAL.md`](proceso/BACKLOG_INICIAL.md) | Backlog inicial de issues, hitos, etiquetas y CODEOWNERS (se crea con `scripts/github/`) |
| [`proceso/BACKLOG_INICIAL.md`](proceso/BACKLOG_INICIAL.md) | Backlog inicial de issues, hitos, etiquetas y CODEOWNERS (se crea con `scripts/github/`) |
| [`DOCUMENTOS_VIVOS.md`](DOCUMENTOS_VIVOS.md) | Enlaces a los documentos editables (propuesta de valor, contenido e inventario de pantallas) |

