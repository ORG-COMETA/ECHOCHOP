# Revisión de la matriz de decisiones

Revisión de [`matriz-de-decisiones.md`](matriz-de-decisiones.md) (propuesta del equipo para votación). No sustituye la votación: señala qué ajustar antes de votar.

## Lo que está bien

- Los subtotales, porcentajes y sensibilidades de las 7 matrices coinciden con los pesos declarados.
- Marca los puntajes sin evidencia como SUPUESTO y aclara que declarar un dominio no lo demuestra.
- Deja lo incierto como PENDIENTE (tarifas, país del comercio, alcance del agente).
- Descarta Rust con criterio.

## Lo que se debería corregir

1. **La escala de conocimiento no se aplica igual en todas las filas.** Por la regla, 3 o más personas dan 5 y 2 personas dan 4. PostgreSQL (4 personas) recibe 4 y MySQL (3 personas) recibe 3. Con la regla bien aplicada son 97 contra 94: el orden no cambia, pero la ventaja baja de 8 a 3 puntos. En D2, Django REST (2 personas) debería ser 4: 92 contra 84.
2. **D3 se decide por un supuesto.** Las mismas personas declaran React con TypeScript (3) y React con JavaScript (4). De ahí salen los 10 puntos de diferencia; no conviene cerrar con eso.
3. **Faltan criterios que el equipo pidió:** seguridad, funcionalidad y escalabilidad no puntúan. En IA, el criterio clave es qué tan bien el modelo usa herramientas (*tool calling*); hay que verificarlo antes de elegir un modelo local. En pagos, el costo vale 1 para las tres opciones y no desempata.
4. **D6 compara solo tres proveedores de LLM.** Hay otros con capa gratuita, y las condiciones cambian: revisar las vigentes.
5. **Formato roto:** hay secciones pegadas y la línea de sensibilidad de D2 quedó mezclada con el texto de Rust.

## Cómo cambia la recomendación

| Tema | Antes | Con la matriz |
|---|---|---|
| Backend | NestJS | Spring Boot, si 2 o más personas lo dominan de verdad |
| Frontend | Next.js | React con Vite, porque nadie declara Next.js |
| TypeScript o JavaScript | TypeScript | TypeScript solo si al menos 2 personas lo usan con soltura |
| Base de datos | PostgreSQL | Igual |
| IA | SDK directo | Casi empate; SDK directo salvo que quien declara LangChain lo domine |
| Pagos | Stripe de prueba | Bloqueado por país del comercio y tarifas: interfaz propia, mock y un sandbox |

## Antes de votar

1. Encuesta de 5 minutos: cada persona califica de 1 a 5 su dominio de cada tecnología y cita un proyecto donde la usó.
2. Prueba de un día: un flujo mínimo de API a base de datos y a una llamada al modelo de IA.
3. Recalcular con puntajes evidenciados y agregar seguridad y funcionalidad.
4. Registrar cada decisión como un ADR corto en [`adr/`](adr/ADR-000-plantilla.md).
