# Infraestructura y despliegue

**Dueño:** squad QA y DevOps · **Estado:** propuesta. La regla del equipo prioriza software abierto y niveles gratuitos, y **no se asume que hosting, cuotas ni transacciones sean gratuitos por defecto**: se verifican los límites vigentes antes de depender de ellos.

## Entornos

| Entorno | Para qué | Cómo se levanta |
|---|---|---|
| Local | Desarrollo | `docker compose up` (**PENDIENTE** de crear) |
| Integración (staging) | Probar `develop` | Despliegue desde `develop` (**PENDIENTE** de proveedor) |
| Demo | Mostrar la versión estable | Despliegue desde `main` por hitos (**PENDIENTE** de proveedor) |

## Servicios

| Servicio | Puerto | Notas |
|---|---|---|
| frontend | PENDIENTE | Aplicación web |
| backend | PENDIENTE | API REST con endpoint de salud |
| ai-core | PENDIENTE | Servicio del Copilot, comunicado con el backend por clave interna |
| base de datos | PENDIENTE | Volumen persistente en local |
| caché (opcional) | PENDIENTE | Solo si se mide la necesidad |

## Configuración y secretos

- Variables en `.env` (local) y en el proveedor (entornos remotos). Nombres en `.env.example`.
- Nunca se suben secretos al repositorio. Se rotan si se filtran.
- Las llaves del LLM y de la pasarela se limitan a modo de prueba.

## CI/CD

- **CI:** `.github/workflows/ci.yml` con `ci-gate` obligatorio (ver [Gestión de GitHub](../proceso/GESTION_GITHUB.md)).
- **CD:** despliegue automático desde `develop` y `main`. **PENDIENTE** hasta elegir hosting.

## Elección de hosting (criterios)

Gratuidad con límites conocidos, despliegue desde contenedores o repositorio, base de datos gestionada, soporte de variables secretas, región cercana y servicios que no se “duerman” durante la demo. La decisión se registra como ADR.

## Observabilidad mínima

- Endpoint `/health` en backend y ai-core.
- Logs estructurados sin datos personales.
- Seguimiento de errores (herramienta **PENDIENTE**).

## Datos y respaldo

- Migraciones versionadas.
- Respaldo antes de cada hito y datos de demostración reproducibles con un script.
- Sin datos personales reales ni datos de tarjeta.

## Seguridad de infraestructura

HTTPS, cabeceras de seguridad, límites de uso (*rate limiting*), escaneo de imágenes y de dependencias en CI y secretos fuera de Git.

## Ruta de crecimiento

| Etapa | Qué se usa | Qué se agrega después |
|---|---|---|
| Hackathon (5 semanas) | Contenedores, base de datos relacional y pagos de prueba | Nada: lo importante es terminar |
| Piloto | Caché, almacenamiento de objetos y seguimiento de errores | Métricas y alertas básicas |
| Producto | Réplicas, búsqueda dedicada, colas e infraestructura como código | Extraer motor de huella o Copilot como servicios |

No se justifican Kubernetes, buses de mensajes ni microservicios en el MVP.

## Lista previa a la demo

- [ ] Servicios despiertos y probados.
- [ ] Datos de demostración cargados.
- [ ] Llaves vigentes y límites de cuota revisados.
- [ ] Video de respaldo grabado.
- [ ] Plan B si falla la red.
