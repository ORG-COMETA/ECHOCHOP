# Arquitectura

**Estado:** propuesta · **Dueño:** Tech Lead · Las decisiones se registran como [ADR](adr/ADR-000-plantilla.md).

## Principios

1. **Monolito modular** y un servicio de IA independiente. Sin microservicios por el tamaño del equipo y el plazo.
2. **Servicios sin estado:** la sesión va en el token y los archivos fuera del servidor.
3. **Contratos primero:** OpenAPI acordado antes de implementar en paralelo.
4. **Todo cifra ambiental viaja con fuente, nivel de confianza y versión de metodología.**
5. **La pasarela de pago y el LLM quedan detrás de una interfaz propia** para poder cambiar de proveedor.

## Componentes

```text
Frontend  →  Backend (API REST)  →  PostgreSQL
                  ↓
              ai-core  →  LLM por API
```

| Componente | Responsabilidad |
|---|---|
| Frontend | Tienda, checkout, dashboard y panel de marca |
| Backend | Autenticación, catálogo, carrito, pedidos, pagos, motor de huella e impacto |
| ai-core | Eco-Copilot: agente con herramientas que consulta la API del backend |
| Base de datos | Datos transaccionales y de huella, con migraciones versionadas |

## Contratos

| Contrato | Entre | Fuente canónica |
|---|---|---|
| API de la tienda | Frontend y Backend | [`contratos/openapi.yaml`](contratos/openapi.yaml) (v0.1, propuesta) |
| Herramientas del Copilot | ai-core y Backend | Rutas `/internal/tools/*` de [`contratos/openapi.yaml`](contratos/openapi.yaml) |
| Servicio del Copilot | Backend y ai-core | [`contratos/ai-core.openapi.yaml`](contratos/ai-core.openapi.yaml) (v0.1, propuesta) |

### Eco-Copilot: herramientas

| Herramienta | Función |
|---|---|
| `buscar_productos` | Filtra por categoría, material, impacto o presupuesto |
| `consultar_huella` | Devuelve el desglose, la fuente y el nivel de confianza |
| `sugerir_alternativa` | Propone un producto de menor impacto con el ahorro de CO₂e y de precio |
| `armar_carrito_sostenible` | Arma un carrito dentro de un presupuesto |

Las herramientas llaman a la **API del backend**, no a la base de datos. El agente responde solo con datos de las herramientas, cita la fuente y dice “no tengo datos” cuando no los hay.

## Decisiones abiertas

La [matriz de decisiones](matriz-de-decisiones.md) del equipo es la entrada para votar (con [observaciones previas](matriz-de-decisiones-revision.md)). Una mención en el chat no demuestra dominio: los puntajes se validan con evidencia.

| Decisión | Opciones en discusión | Estado |
|---|---|---|
| Framework de backend | Spring Boot, NestJS, Django REST | **PENDIENTE** |
| Frontend | React + Vite (TypeScript o JavaScript), Next.js | **PENDIENTE** (TypeScript o JavaScript) |
| Base de datos | PostgreSQL (propuesta), MySQL, MongoDB | **PENDIENTE** de confirmar |
| Servicio de IA | FastAPI con SDK directo o con LangChain | **PENDIENTE** (depende de la complejidad del agente) |
| Proveedor de LLM | Gemini API, Ollama local, OpenAI API | **PENDIENTE** (cuotas, costo y calidad con herramientas) |
| Pasarela de pago | Mercado Pago, Stripe, PayPal | **PENDIENTE** (país del comercio y tarifas); la demo usa sandbox o mock |
| Hosting | Por definir | **PENDIENTE** |

## Seguridad

Validación de entradas en el backend, contraseñas con hash, tokens firmados, roles por ruta, secretos fuera de Git y datos de tarjeta delegados a la pasarela. Detalle operativo en [infraestructura](../infraestructura/INFRAESTRUCTURA.md).

## Escalabilidad (visión, no alcance del MVP)

Servicios sin estado, caché y CDN, almacenamiento de objetos y, más adelante, extraer el motor de huella o el Copilot como servicios propios.
