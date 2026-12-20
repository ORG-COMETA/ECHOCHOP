# Modelo de datos

**Estado:** propuesta · **Dueño:** squad IA y Datos con Backend · La base de datos relacional es propuesta (ver [arquitectura](../arquitectura/ARQUITECTURA.md)).

## Diagrama

```mermaid
erDiagram
    USUARIO ||--o{ PEDIDO : realiza
    MARCA ||--o{ PRODUCTO : vende
    MARCA ||--o{ MARCA_CERTIFICACION : tiene
    CERTIFICACION ||--o{ MARCA_CERTIFICACION : respalda
    PRODUCTO ||--|| HUELLA : tiene
    PRODUCTO ||--o{ PRODUCTO_MATERIAL : usa
    MATERIAL ||--o{ PRODUCTO_MATERIAL : compone
    FACTOR_EMISION ||--o{ HUELLA_FACTOR : alimenta
    HUELLA ||--o{ HUELLA_FACTOR : usa
    PEDIDO ||--o{ ITEM_PEDIDO : contiene
    PRODUCTO ||--o{ ITEM_PEDIDO : se_compra
    PEDIDO ||--|| IMPACTO : genera
```

## Entidades principales

| Entidad | Campos clave |
|---|---|
| Usuario | id, correo, hash de contraseña, rol (cliente, marca, admin), consentimiento y fecha |
| Marca | id, nombre, historia, país, usuario responsable |
| Producto | id, marca, nombre, descripción, precio (COP), categoría, origen, stock, estado |
| Material | id, nombre |
| Huella | producto, total, materiales, producción, transporte, embalaje, fin de vida, nivel de impacto, nivel de confianza, versión de metodología, fecha |
| Factor de emisión | id, nombre, unidad, valor, fuente, enlace, año |
| Certificación | id, nombre, entidad emisora, qué garantiza, estado de verificación |
| Pedido | id, usuario, estado, total, huella total, fecha |
| Ítem de pedido | pedido, producto, cantidad, precio y huella al momento de la compra |
| Impacto | pedido, CO₂e evitado, referencia de comparación |
| Artículo educativo | id, título, resumen, cuerpo, tema, fuentes |

## Reglas

1. **Los precios y la huella se copian al ítem del pedido**: el historial no cambia si el catálogo cambia.
2. Todo dato de huella guarda fuente, nivel de confianza y versión de metodología.
3. Migraciones versionadas y reproducibles; **decidir un solo lugar** (backend o `database/`).
4. Semillas sintéticas en `test-data/` o `database/seeds/`, sin datos personales reales.
5. Se guardan los datos mínimos y con consentimiento explícito. **Nunca** datos de tarjeta.
6. Los campos de texto de interfaz viven en archivos de strings, no en la base de datos, salvo el contenido editable por marcas.

## Pendientes

Tanto el diccionario de datos completo, índices y restricciones, y estrategia de respaldo.
