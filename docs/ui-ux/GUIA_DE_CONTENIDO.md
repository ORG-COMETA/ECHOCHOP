# Guía de contenido

**Dueño:** coordinación de producto con Frontend · Versión resumida para el repositorio. La versión ampliada (voice chart, tone map de 10 contextos, microcopy, modelo de contenido y taxonomías) está en el documento *Portafolio de contenido*.

**Regla madre:** si no podemos respaldar una afirmación ambiental con un dato y una fuente, no la escribimos.

## Voz

| Atributo | Sí es | No es |
|---|---|---|
| Transparente | Honesta, muestra fuentes y límites | Vaga o exagerada |
| Cercana | Amable, de tú, frases cortas | Informal en exceso |
| Rigurosa | Precisa, con unidades | Técnica sin explicar o alarmista |
| Esperanzadora | Celebra el progreso posible | Culpabilizadora o triunfalista |

## Tono por momento

| Momento | Tono |
|---|---|
| Descubrimiento | Inspirador y claro |
| Detalle de producto | Riguroso y transparente |
| Carrito y swap | Amable, sin presión |
| Pago y errores | Calmado, empático y directo |
| Confirmación | Celebratorio y sobrio |
| Copilot sin datos | Honesto y humilde |

## Reglas de estilo

1. Estilo oración (mayúscula solo al inicio y en nombres propios), también en botones.
2. Botones con verbo y objeto, máximo 4 palabras.
3. Huella en kg CO₂e con coma decimal y una decimal: 2,1 kg CO₂e.
4. Pesos con punto de miles y sin decimales: $48.900.
5. Fechas con mes en texto: 7 de diciembre de 2026.
6. Exclamaciones solo en confirmaciones; emojis nunca en errores, pagos ni datos.
7. Frases de máximo 20 palabras y trato de tú.
8. Los errores dicen qué pasó y cómo solucionarlo, sin culpar.

## Glosario esencial

| Usar | Evitar |
|---|---|
| Huella de carbono | Huella ecológica |
| CO₂e | CO2 |
| Eco-badge | Sello, medalla |
| Swap | Reemplazo |
| Nivel de confianza del dato | Fiabilidad |
| Eco-Copilot | Chatbot |
| Dato de demostración | Dato falso |

## Palabras que no usamos sin dato y fuente

“Ecológico”, “100% verde”, “amigable con el planeta”, “cero impacto”, “neutro en carbono”, “natural”.

## Textos en el código

Viven en archivos de strings (`es.json`) con claves `pantalla.componente.elemento`. Nada de texto fijo dentro de los componentes.

## Gobernanza

Se revisa al cierre de cada sprint y antes de cada hito. Los cambios entran por Pull Request con la lista: glosario, reglas de estilo, fuente y confianza de las cifras, estados completos.
