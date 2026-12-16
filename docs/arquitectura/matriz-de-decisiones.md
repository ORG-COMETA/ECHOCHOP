# Matriz de decisiones de arquitectura

**Estado:** propuesta para votación del equipo. **Pesos revisados por la regla de gratuidad:** conocimiento 5, tiempo 5, costo 5, ecosistema 3, despliegue 3. Escala de puntajes: 1–5. Máximo ponderado: 105.

**Regla de conocimiento:** 5 = 3+ personas dominan; 4 = 2; 3 = 1 domina y otras tienen nociones; 2 = una persona o solo nociones; 1 = nadie. Una mención en el chat no demuestra dominio. Puntajes no evidenciados se marcan SUPUESTO.

**Cálculo:** cada subtotal es peso×puntaje. Se comprobó por dos métodos independientes: (1) suma de productos fila a fila y (2) producto escalar de vector de pesos `[5,5,5,3,3]` por vector de puntajes. Porcentaje = total/105×100. Sensibilidad = suma de puntajes con todos los pesos en 1.

**Condición de gratuidad:** priorizar software abierto y niveles gratuitos. No se considera que hosting, hardware, límites de cuota ni transacciones sean gratuitos por defecto. No se fijan proveedor de hosting ni librería UI (ADR posterior).

## D1 — Monorepo o multirepo

**Opciones:** Monorepo, Multirepo

| Criterio | Peso | Monorepo | Multirepo |
|---|---:|---|---|
| Conocimiento del equipo | 5 | 4 — SUPUESTO: Un monorepo facilita contratos entre squads | 2 — SUPUESTO: La coordinación entre repos añade trabajo |
| Tiempo de entrega | 5 | 5 — SUPUESTO: Cambios de docs y contratos en un lugar | 2 — SUPUESTO: Configurar y coordinar varios repos consume tiempo |
| Costo | 5 | 5 — SUPUESTO: Git y repositorio privado se usan en capa gratuita | 5 — SUPUESTO: Mismo costo base en capa gratuita |
| Ecosistema | 3 | 4 — SUPUESTO: Playbook y ejemplos favorecen monorepo | 3 — SUPUESTO: Herramientas soportan ambos modelos |
| Despliegue | 3 | 4 — SUPUESTO: Carpetas separan servicios aunque compartan repo | 3 — SUPUESTO: Servicios pueden desplegarse desde repos separados |
| **Total ponderado** | **105 máx.** | **94/105 (89,5%)** | **63/105 (60,0%)** |

**Recomendación provisional:** monorepo (94 vs. 63). Sensibilidad con pesos iguales: 22 vs. 15, no cambia. Los puntajes de organización son SUPUESTO y deben validarse en la votación.

**Sensibilidad (pesos iguales):** Monorepo 22 / Multirepo 15.## D2 — Framework backend

**Opciones:** Spring Boot, NestJS, Django REST. Rust/Axum se descarta como opción de entrega: Patrick lo declara en aprendizaje, sin experiencia de dominio en el equipo.

| Criterio | Peso | Spring Boot | NestJS | Django REST |
|---|---:|---|---|---|
| Conocimiento del equipo | 5 | 4 — SUPUESTO: Alberto y Diego declaran Java y Spring | 2 — SUPUESTO: Patrick declara experiencia previa con NestJS | 3 — SUPUESTO: Estefani y Patrick declaran Django REST |
| Tiempo de entrega | 5 | 4 — SUPUESTO: Spring encaja con experiencia backend declarada | 3 — SUPUESTO: NestJS requiere validar dominio del equipo | 3 — SUPUESTO: Django REST está declarado por dos personas |
| Costo | 5 | 5 — SUPUESTO: Framework abierto; uso local sin pago | 5 — SUPUESTO: Framework abierto; uso local sin pago | 5 — SUPUESTO: Framework abierto; uso local sin pago |
| Ecosistema | 3 | 5 — SUPUESTO: Spring ofrece web, seguridad y operación | 4 — SUPUESTO: NestJS integra TypeScript y módulos | 4 — SUPUESTO: Django REST aporta API sobre Django |
| Despliegue | 3 | 4 — SUPUESTO: Opciones gratuitas dependen del proveedor elegido | 4 — SUPUESTO: Opciones gratuitas dependen del proveedor elegido | 4 — SUPUESTO: Opciones gratuitas dependen del proveedor elegido |
| **Total ponderado** | **105 máx.** | **92/105 (87,6%)** | **74/105 (70,5%)** | **79/105 (75,2%)** |

**Recomendación provisional:** Spring Boot (92 vs. 74 vs. 79). Sensibilidad con pesos iguales: 22 / 18 / 19, no cambia. NestJS tiene un declarante con experiencia; Django REST dos; una mención no prueba dominio.

**Sensibilidad (pesos iguales):** Spring Boot 22 / NestJS 18 / Django REST. Rust/Axum se descarta como opción de entrega: Patrick lo declara en aprendizaje 19.## D3 — Framework frontend

**Opciones:** React + Vite + TypeScript, Next.js, React + Vite + JavaScript

| Criterio | Peso | React + Vite + TypeScript | Next.js | React + Vite + JavaScript |
|---|---:|---|---|---|
| Conocimiento del equipo | 5 | 3 — SUPUESTO: Varias personas declaran React y TypeScript | 1 — SUPUESTO: Nadie declara experiencia con Next.js | 4 — SUPUESTO: Varias personas declaran React y JavaScript |
| Tiempo de entrega | 5 | 4 — SUPUESTO: Tipos ayudan, aunque añaden configuración | 3 — SUPUESTO: SSR añade decisiones no requeridas por PDF | 5 — SUPUESTO: Stack familiar y configuración directa |
| Costo | 5 | 5 — SUPUESTO: Herramientas abiertas; uso local gratuito | 5 — SUPUESTO: Herramientas abiertas; uso local gratuito | 5 — SUPUESTO: Herramientas abiertas; uso local gratuito |
| Ecosistema | 3 | 4 — SUPUESTO: Vite y TypeScript cuentan con ecosistema amplio | 5 — SUPUESTO: Next integra rutas y renderizado | 4 — SUPUESTO: React y Vite cuentan con ecosistema amplio |
| Despliegue | 3 | 4 — SUPUESTO: Build estático puede usar hosting gratuito | 4 — SUPUESTO: Capas gratuitas varían por proveedor | 4 — SUPUESTO: Build estático puede usar hosting gratuito |
| **Total ponderado** | **105 máx.** | **84/105 (80,0%)** | **72/105 (68,6%)** | **94/105 (89,5%)** |

**Recomendación provisional:** React + Vite + JavaScript (94 vs. 84 vs. 72). Sensibilidad con pesos iguales: 22 / 20 / 18, no cambia. El requisito de tipado no está en el PDF; confirmar TypeScript en PRD.

**Sensibilidad (pesos iguales):** React + Vite + TypeScript 20 / Next.js 18 / React + Vite + JavaScript 22.## D4 — Base de datos

**Opciones:** PostgreSQL, MySQL, MongoDB

| Criterio | Peso | PostgreSQL | MySQL | MongoDB |
|---|---:|---|---|---|
| Conocimiento del equipo | 5 | 4 — SUPUESTO: Cuatro perfiles declaran PostgreSQL | 3 — SUPUESTO: Tres perfiles declaran MySQL | 2 — SUPUESTO: Un perfil declara MongoDB |
| Tiempo de entrega | 5 | 4 — SUPUESTO: Relacional encaja con catálogo y pedidos | 4 — SUPUESTO: Relacional encaja con catálogo y pedidos | 3 — SUPUESTO: Documentos requieren validar consistencia de pedidos |
| Costo | 5 | 5 — SUPUESTO: Edición comunitaria disponible sin licencia de pago | 5 — SUPUESTO: Edición comunitaria disponible sin licencia de pago | 5 — SUPUESTO: Edición comunitaria disponible sin licencia de pago |
| Ecosistema | 3 | 5 — SUPUESTO: Ampliamente usado en aplicaciones transaccionales | 4 — SUPUESTO: Amplio soporte de herramientas | 4 — SUPUESTO: Amplio soporte de documentos |
| Despliegue | 3 | 4 — SUPUESTO: Bases gestionadas gratuitas con límites variables | 4 — SUPUESTO: Opciones gratuitas dependen del proveedor | 4 — SUPUESTO: Opciones gratuitas dependen del proveedor |
| **Total ponderado** | **105 máx.** | **92/105 (87,6%)** | **84/105 (80,0%)** | **74/105 (70,5%)** |

**Recomendación provisional:** PostgreSQL (92 vs. 84 vs. 74). Sensibilidad con pesos iguales: 22 / 20 / 18, no cambia. Decisión abierta; confirmar modelo de datos y dominio del equipo.

**Sensibilidad (pesos iguales):** PostgreSQL 22 / MySQL 20 / MongoDB 18.## D5 — Servicio de IA

**Opciones:** FastAPI + LangChain, FastAPI + SDK directo

| Criterio | Peso | FastAPI + LangChain | FastAPI + SDK directo |
|---|---:|---|---|
| Conocimiento del equipo | 5 | 3 — SUPUESTO: Estefani declara LangChain; Alberto declara nociones | 2 — SUPUESTO: El equipo declara FastAPI, no SDKs específicos |
| Tiempo de entrega | 5 | 3 — SUPUESTO: Abstracción acelera flujos complejos, añade aprendizaje | 4 — SUPUESTO: Menos capas para alcance aún no definido |
| Costo | 5 | 5 — SUPUESTO: Frameworks abiertos y ejecución local gratuita | 5 — SUPUESTO: Frameworks abiertos y ejecución local gratuita |
| Ecosistema | 3 | 4 — SUPUESTO: LangChain ofrece integraciones; evalúese necesidad real | 3 — SUPUESTO: SDK directo reduce dependencias externas |
| Despliegue | 3 | 4 — SUPUESTO: FastAPI desplegable en capas gratuitas sujetas a límites | 4 — SUPUESTO: FastAPI desplegable en capas gratuitas sujetas a límites |
| **Total ponderado** | **105 máx.** | **79/105 (75,2%)** | **76/105 (72,4%)** |

Puntaje preliminar: LangChain 79 vs. SDK directo 76; sensibilidad con pesos iguales 19 vs. 18. No cerrar antes de que el PRD defina el agente y su complejidad.

**Sensibilidad (pesos iguales):** FastAPI + LangChain 19 / FastAPI + SDK directo 18.## D6 — Proveedor de LLM

**Opciones:** Gemini API, Ollama local, OpenAI API

| Criterio | Peso | Gemini API | Ollama local | OpenAI API |
|---|---:|---|---|---|
| Conocimiento del equipo | 5 | 1 — SUPUESTO: No se declara experiencia con Gemini API | 2 — SUPUESTO: Patrick declara Ollama | 1 — SUPUESTO: No se declara experiencia con API de OpenAI |
| Tiempo de entrega | 5 | 4 — SUPUESTO: API gestionada evita operar modelo local | 3 — SUPUESTO: Requiere capacidad y operación local | 4 — SUPUESTO: API gestionada evita operar modelo local |
| Costo | 5 | 4 — SUPUESTO: Google ofrece nivel gratuito limitado; condiciones aplican | 5 — SUPUESTO: Software libre; costo de hardware PENDIENTE | 1 — SUPUESTO: No se asume capa gratuita para inferencia API |
| Ecosistema | 3 | 4 — SUPUESTO: SDK y documentación oficial disponibles | 4 — SUPUESTO: Patrick declara uso; modelos dependen del entorno | 5 — SUPUESTO: Ecosistema de APIs y SDKs amplio |
| Despliegue | 3 | 4 — SUPUESTO: Servicio remoto; cuotas y regiones por verificar | 2 — SUPUESTO: Requiere hardware local o infraestructura propia | 4 — SUPUESTO: Servicio remoto; plan y región por verificar |
| **Total ponderado** | **105 máx.** | **69/105 (65,7%)** | **68/105 (64,8%)** | **57/105 (54,3%)** |

Gemini 69 vs. Ollama 68 vs. OpenAI API 57; pesos iguales 17 / 16 / 15. Gemini tiene nivel gratuito limitado según documentación oficial; revisar cuotas y términos de datos. Ollama exige hardware, costo PENDIENTE. OpenAI API no se asume gratuita y no satisface hoy la restricción sin verificar una opción gratuita vigente. Decisión pendiente del PRD.

**Sensibilidad (pesos iguales):** Gemini API 17 / Ollama local 16 / OpenAI API 15.## D7 — Pasarela de pago

**Opciones:** Mercado Pago, Stripe, PayPal

Los países de residencia del equipo (México, Colombia y Costa Rica) no determinan dónde se registrará el comercio. La documentación consultada lista México y Colombia para Mercado Pago, y México para Stripe; disponibilidad, características y tarifas para el caso concreto quedan PENDIENTE VERIFICAR.

| Criterio | Peso | Mercado Pago | Stripe | PayPal |
|---|---:|---|---|---|
| Conocimiento del equipo | 5 | 1 — SUPUESTO: No se declaran integraciones previas de pagos | 1 — SUPUESTO: No se declaran integraciones previas de pagos | 1 — SUPUESTO: No se declaran integraciones previas de pagos |
| Tiempo de entrega | 5 | 4 — SUPUESTO: Checkout y guías oficiales disponibles | 4 — SUPUESTO: SDKs y guías oficiales disponibles | 3 — SUPUESTO: Integración requiere confirmar productos regionales |
| Costo | 5 | 1 — SUPUESTO: La transacción productiva tiene costo; tarifa PENDIENTE VERIFICAR | 1 — SUPUESTO: La transacción productiva tiene costo; tarifa PENDIENTE VERIFICAR | 1 — SUPUESTO: La transacción productiva tiene costo; tarifa PENDIENTE VERIFICAR |
| Ecosistema | 3 | 5 — SUPUESTO: Medios de pago locales y checkout regional | 5 — SUPUESTO: Amplio ecosistema de integración | 5 — SUPUESTO: API internacional y checkout conocido |
| Despliegue | 3 | 2 — SUPUESTO: País del comercio aún no definido | 2 — SUPUESTO: Disponibilidad distinta entre países del equipo | 2 — SUPUESTO: Funciones y retiros varían por país |
| **Total ponderado** | **105 máx.** | **51/105 (48,6%)** | **51/105 (48,6%)** | **46/105 (43,8%)** |

Mercado Pago 51, Stripe 51, PayPal 46; sensibilidad pesos iguales 13 / 13 / 12. Empate entre Mercado Pago y Stripe; decisión bloqueada por país del comercio y tarifas. Sandbox de prueba no implica procesamiento productivo gratuito. Hasta resolverlo, limitar la demo a sandbox/mock y no comprometer pagos reales.

**Sensibilidad (pesos iguales):** Mercado Pago 13 / Stripe 13 / PayPal 12.

## Fuentes técnicas y comerciales verificadas

- Spring Boot documenta aplicaciones independientes, web y capacidades operativas; la versión no está decidida: https://docs.spring.io/spring-boot/reference/
- Google Gemini API pricing y condiciones de nivel gratuito (cambian; revisar antes de integrar): https://ai.google.dev/gemini-api/docs/pricing
- Mercado Pago documenta soluciones para México, Colombia y otros países listados: https://www.mercadopago.com.mx/developers/es/docs/getting-started
- Stripe global availability lista México; Colombia y Costa Rica no figuran en la lista consultada: https://stripe.com/global
- PayPal country codes incluye Colombia, México y Costa Rica; capacidades concretas varían: https://developer.paypal.com/reference/country-codes
- Tarifas exactas de pasarela por país, moneda y producto: **PENDIENTE VERIFICAR** en documentación oficial comercial antes de la decisión.
- Alcance del agente de IA, uso de datos y presupuesto: **PENDIENTE** del PRD.