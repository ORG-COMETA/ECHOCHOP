# EcoShop

**Compra con huella visible.** Tienda en línea sostenible donde cada producto muestra su huella de carbono con fuente y nivel de confianza, y un asesor de IA (Eco-Copilot) ayuda a elegir mejor sin inventar cifras.

> **Estado:** en desarrollo · **Plazo:** 5 semanas desde el 7 de diciembre de 2026 · **Origen:** reto EcoShop E-commerce Platform.
> Lo no decidido se marca **PENDIENTE**. Lo provisional se marca **SUPUESTO**.

## Qué incluye

| Prioridad | Módulos |
|---|---|
| **MVP** | Catálogo con filtros, carrito con swap sostenible, checkout con pago de prueba, motor de huella, eco-badges, Eco-Copilot, dashboard de impacto, cuentas y roles |
| **MVP básico** | Panel de marca, certificaciones, trazabilidad, contenido educativo |
| **Extra** | Eco-wallet, modo comparativo, modo oscuro y huella de la web |

Detalle en [`docs/producto/`](docs/producto/VISION_Y_PROPUESTA_DE_VALOR.md).

## Arquitectura en una mirada

```text
Frontend  →  Backend (API REST)  →  PostgreSQL
                  ↓
              ai-core (Eco-Copilot)  →  LLM por API
```

Monolito modular con un servicio de IA independiente. Detalle y decisiones abiertas en [`docs/arquitectura/`](docs/arquitectura/ARQUITECTURA.md). Contratos de API (OpenAPI) en [`docs/arquitectura/contratos/`](docs/arquitectura/contratos/README.md).

## Estructura del repositorio

```text
.github/        Workflows de CI, plantillas de issues y PR, y CODEOWNERS
scripts/        Scripts de apoyo (creación de issues en GitHub)
backend/        API REST
frontend/       Aplicación web
ai-core/        Eco-Copilot (Python + FastAPI)
database/       Migraciones y semillas (según decisión del ORM)
test-data/      Datos sintéticos de demostración
e2e/            Pruebas de extremo a extremo
infrastructure/ Scripts y apoyo de despliegue
docs/           Documentación, un documento por área
```

## Cómo empezar

```bash
git clone <URL-DEL-REPOSITORIO>
cd ecoshop
cp .env.example .env     # completar valores locales; nunca subir .env
docker compose up        # PENDIENTE: disponible tras la tarea de Docker Compose
```

Los comandos de cada módulo se documentan en su propio `README.md` cuando existan y estén verificados.

## Documentación

Índice completo en [`docs/README.md`](docs/README.md). Documentos editables fuera del repositorio en [`docs/DOCUMENTOS_VIVOS.md`](docs/DOCUMENTOS_VIVOS.md); propuestas de logo en [`docs/ui-ux/logo/`](docs/ui-ux/logo/README.md).

## Cómo contribuir

Lee [`CONTRIBUTING.md`](CONTRIBUTING.md): ramas, commits, Pull Requests, definición de Listo y de Terminado.

## Licencia

**PENDIENTE** (decidir antes de volver público el repositorio).
