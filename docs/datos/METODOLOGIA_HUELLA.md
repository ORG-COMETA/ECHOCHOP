# Metodología de huella de carbono

**Versión de la metodología:** v0.1 (borrador) · **Dueño:** squad IA y Datos

> Esta metodología es la base de toda cifra que ve una persona. Un cambio de fórmula o de factores es un **cambio de contrato**: se acuerda en el hilo de arquitectura y sube la versión.

## Fórmula

```text
huella = materiales + producción + transporte + embalaje + fin de vida (opcional)
transporte = distancia × factor del modo de transporte
materiales = suma(masa del material × factor de emisión del material)
```

Unidad: **kg CO₂e** (dióxido de carbono equivalente), con una decimal en pantalla.

## Factores de emisión

Cada factor guarda: nombre, unidad, valor, **fuente con enlace**, año y versión.

| Estado | Detalle |
|---|---|
| Fuentes | **PENDIENTE**: elegir y citar bases públicas |
| Alcance | Materiales, modos de transporte, embalajes y tratamiento de fin de vida |
| Datos | Sintéticos pero creíbles; se muestran como “Dato de demostración” |

## Nivel de confianza

| Nivel | Significado |
|---|---|
| Verificado | Dato respaldado por certificado o fuente oficial |
| Estimado | Calculado con factores públicos |
| De demostración | Dato sintético de prueba |

## Eco-badges

Se asignan **por categoría** con percentiles: bajo, medio, alto. “Compensado” solo con compensación verificada (equivale al nivel “neutro” del reto).

| Aspecto | Estado |
|---|---|
| Umbrales por categoría | **PENDIENTE** (fijar al cargar el catálogo) |
| Regla | Un producto se compara solo con su categoría |

## Equivalencias

Tabla propia con fuente (por ejemplo, km en carro). No se improvisan. Formato: “Evitaste 2 kg de CO₂e. Equivale a 9 km sin usar un carro.” (cifras de ejemplo).

## Reglas de uso

1. Toda cifra se muestra con unidad, fuente y nivel de confianza.
2. Los ahorros se expresan contra una **referencia explícita** (la opción estándar de la categoría).
3. No se usan palabras como “ecológico” o “100% verde” sin dato.
4. Cada cálculo guarda la versión de la metodología y la fecha.
5. El Copilot solo cita lo que devuelve esta metodología.

## Límites

La huella es solo una estimación. Se informa el nivel de confianza y no se promete precisión que no existe.
