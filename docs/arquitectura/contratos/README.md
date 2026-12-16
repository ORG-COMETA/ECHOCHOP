# Contratos de API

**Versión:** 0.1 (propuesta para acuerdo del equipo) · **Dueño:** Tech Lead, con Backend, Frontend e IA y Datos

| Archivo | Entre quiénes | Qué define |
|---|---|---|
| [`openapi.yaml`](openapi.yaml) | Frontend ↔ Backend, y ai-core ↔ Backend (herramientas internas) | La API de la tienda: cuentas, catálogo, huella, carrito, pedidos, impacto, panel de marca, contenido, Copilot y las 4 herramientas |
| [`ai-core.openapi.yaml`](ai-core.openapi.yaml) | Backend ↔ ai-core | El servicio del Eco-Copilot (`/v1/chat`) |

Los contratos son **independientes de la tecnología del backend** (PENDIENTE). Ambos archivos validan como OpenAPI 3.0.3.

## Cómo verlos

Abre el archivo en cualquier visor de OpenAPI (por ejemplo Swagger Editor o Redoc) para ver la documentación navegable.

## Convenciones

- Base `/api/v1`, JSON, errores `application/problem+json` con un `code` estable.
- Dinero en pesos colombianos (entero). Huella en kg CO₂e.
- **Toda cifra ambiental trae fuente, nivel de confianza y versión de metodología.** Si el producto no tiene huella, el campo es nulo y el Copilot dice "no tengo datos".
- Precio y huella de un pedido se **copian al ítem** al comprar y no cambian después.
- `POST /checkout` exige `Idempotency-Key`: repetirlo no duplica el pedido ni el cobro.
- Las herramientas del Copilot (`/internal/tools/*`) usan `X-Internal-Key`, nunca se exponen al navegador y no modifican el carrito.

## Pantallas y endpoints

| Pantalla | Endpoints principales |
|---|---|
| Home | `GET /products`, `GET /categories` |
| Registro e inicio de sesión | `POST /auth/register`, `POST /auth/login`, `GET /me` |
| Catálogo | `GET /products`, `GET /categories`, `GET /materials` |
| Detalle de producto | `GET /products/{id}`, `GET /products/{id}/footprint`, `GET /products/{id}/alternatives` |
| Carrito | `GET /cart`, `POST /cart/items`, `PATCH` y `DELETE /cart/items/{id}`, `POST /cart/items/{id}/swap` |
| Checkout y confirmación | `POST /checkout`, `GET /orders/{id}` |
| Mis pedidos | `GET /orders` |
| Eco-Copilot | `POST /copilot/messages` |
| Dashboard de impacto | `GET /impact/me` |
| Metodología | `GET /methodology` |
| Aprende | `GET /articles`, `GET /articles/{slug}` |
| Panel de marca | `GET` y `POST /brand/products`, `PUT /brand/products/{id}`, `PATCH /brand/products/{id}/stock`, `POST /brand/footprint-preview`, `GET /brand/orders`, `GET /brand/metrics` |

## Cómo se cambian

1. Se propone el cambio en el hilo **Arquitectura y Contratos API**.
2. Se edita el archivo por Pull Request, subiendo `info.version` (menor para añadir, mayor para romper).
3. Backend y Frontend aprueban el PR antes del merge.
4. Un cambio que rompe compatibilidad se anuncia antes y no se hace por mensaje privado.

## Cómo se usan

- **Mocks:** el Frontend puede arrancar desde el primer día con un servidor de prueba generado desde `openapi.yaml` (por ejemplo, Prism).
- **Pruebas de contrato:** QA valida que las respuestas reales cumplan el esquema.
- **Cliente tipado:** opcional, generado desde el contrato, si el equipo lo adopta.

## Decisiones pendientes que afectan al contrato

| Tema | Efecto en el contrato |
|---|---|
| Pasarela de pago | `PaymentInfo` es genérico (`nextAction`, `providerReference`); se ajusta al elegir proveedor |
| Bearer o cookie httpOnly | Cambia el esquema de seguridad, no los endpoints |
| Umbrales de eco-badges | No cambia el esquema; sí los valores de `impactLevel` |
| Metodología v1 y fuentes | Cambia el contenido de `Methodology` y de los factores |
| Alcance de la trazabilidad | `traceability` y `TransportLeg` pueden simplificarse |
| Puertos y URLs | Los de `servers` son SUPUESTO |
