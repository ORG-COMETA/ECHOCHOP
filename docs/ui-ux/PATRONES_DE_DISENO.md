# Patrones de diseño de interfaz

**Dueño:** squad Frontend · Cada patrón se implementa **una vez** como componente y se reutiliza.

| Patrón | Cuándo se usa | Reglas |
|---|---|---|
| **Tarjeta de producto** | Catálogo, destacados y resultados del Copilot | Imagen, nombre, precio, huella y badge. Variante sin stock |
| **Eco-badge** | Toda aparición de un producto | Color más texto del nivel. Nunca solo color |
| **Indicador de confianza** | Junto a toda cifra ambiental | Verificado, estimado o de demostración, con enlace a la fuente |
| **Desglose de huella** | Detalle de producto | Gráfico por etapa (materiales, producción, transporte, embalaje) con total y leyenda |
| **Tarjeta de swap** | Carrito, antes de pagar | Muestra el ahorro de CO₂e y de dinero; dos acciones: cambiar o mantener. Sin presión |
| **Burbuja del Copilot** | Chat | Respuesta corta, fuente, confianza y acciones. Variantes: respuesta, sin datos, error |
| **Filtros** | Catálogo | Combinables, con contador de resultados y botón para limpiar |
| **Formularios** | Registro, checkout y panel de marca | Etiqueta visible, ayuda breve, validación al salir del campo, error con solución |
| **Estado vacío** | Carrito, pedidos, dashboard, panel | Título corto, una frase y una acción |
| **Estado de carga** | Datos y respuestas del Copilot | Esqueleto o mensaje breve; nunca pantalla en blanco |
| **Estado de error** | Red, servidor, pago | Qué pasó y cómo seguir; botón para reintentar |
| **Aviso breve (toast)** | Confirmar acciones | Texto corto, desaparece solo, con deshacer cuando aplique |
| **Tarjeta de métrica** | Dashboards | Número, unidad, comparación y equivalencia |
| **Imagen compartible** | Confirmación y dashboard | Impacto evitado con marca discreta y datos de demostración etiquetados |
| **Navegación** | Toda la app | Pocas rutas; Copilot siempre accesible; en móvil, barra inferior |

## Reglas transversales

1. Un solo botón principal por pantalla.
2. Los textos salen de archivos de strings.
3. Cada componente cubre sus estados: normal, foco, deshabilitado, carga y error.
4. Las animaciones son sobrias y respetan la preferencia de movimiento reducido.
5. Los datos de demostración se etiquetan como tales.
