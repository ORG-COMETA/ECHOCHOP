# ai-core (Eco-Copilot)

Servicio de IA de EcoShop (Python + FastAPI como propuesta; **SDK directo o LangChain: PENDIENTE**).

## Qué hace

Agente con herramientas que consulta la API del backend: `buscar_productos`, `consultar_huella`, `sugerir_alternativa` y `armar_carrito_sostenible`. Contratos: [`ai-core.openapi.yaml`](../docs/arquitectura/contratos/ai-core.openapi.yaml) (este servicio) y las rutas `/internal/tools/*` de [`openapi.yaml`](../docs/arquitectura/contratos/openapi.yaml) (herramientas). Arquitectura en [ARQUITECTURA.md](../docs/arquitectura/ARQUITECTURA.md).

## Reglas del agente

1. Responde **solo con datos de las herramientas**.
2. Cita fuente y nivel de confianza en cada cifra.
3. Dice “no tengo datos” cuando no los tiene.
4. No usa lenguaje engañoso ni promete ahorros no calculados.
5. No pide ni expone datos personales.

## Estructura propuesta

```text
app/        Código del servicio
prompts/    Prompts versionados, revisados por Pull Request
tests/      Set de preguntas trampa y pruebas de herramientas
```

## Seguridad

La llave del modelo vive en variables de entorno. La comunicación con el backend usa una clave interna.

## Cómo correrlo

**PENDIENTE:** comandos de instalación, ejecución y pruebas cuando existan y estén verificados.
