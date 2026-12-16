# Backend

API REST de EcoShop. **Tecnología: PENDIENTE** (ver decisiones abiertas en [arquitectura](../docs/arquitectura/ARQUITECTURA.md)).

## Módulos

| Módulo | Responsabilidad |
|---|---|
| Autenticación y roles | Registro, sesión y permisos (cliente, marca, admin) |
| Catálogo | Productos, filtros y fichas |
| Carrito y pedidos | Carrito, swap y pedidos con huella |
| Pagos | Pasarela detrás de una interfaz propia (modo de prueba) |
| Huella | Motor de cálculo según [metodología](../docs/datos/METODOLOGIA_HUELLA.md) |
| Impacto | Dashboard y equivalencias |
| Marca | Productos, inventario y métricas verdes |

## Reglas

- Implementa el contrato [`openapi.yaml`](../docs/arquitectura/contratos/openapi.yaml). Si algo no cabe en él, se cambia el contrato primero, por Pull Request.
- Validación de entradas y errores con formato común.
- Toda cifra ambiental devuelve fuente, nivel de confianza y versión de metodología.
- Sin datos de tarjeta; secretos por variables de entorno.

## Cómo correrlo

**PENDIENTE:** comandos de instalación, ejecución y pruebas cuando existan y estén verificados.
