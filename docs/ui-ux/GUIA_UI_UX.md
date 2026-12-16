# Guía UI/UX

**Dueño:** squad Frontend · Patrones reutilizables en [Patrones de diseño](PATRONES_DE_DISENO.md) · Voz y textos en [Guía de contenido](GUIA_DE_CONTENIDO.md).

## Principios

1. **Mobile-first.**
2. **El impacto siempre visible:** badge y kg CO₂e en toda pantalla con productos.
3. **Una pantalla, una intención**, con un solo botón principal.
4. **Mostrar el porqué:** toda cifra se explica en un tooltip o enlace a la metodología.
5. **El Copilot accesible desde cualquier pantalla.**
6. **Estados completos:** vacío, carga, error y éxito.
7. **Minimalista y calmado:** colores apagados, mucho espacio, sin saturación.

## Flujos clave

| Flujo | Recorrido |
|---|---|
| Compra | Home → Catálogo → Detalle → Carrito (swap) → Checkout → Confirmación |
| Asesoría | Cualquier pantalla → Eco-Copilot → recomendación → agregar al carrito |
| Marca | Inicio de sesión → Crear producto (huella en vivo) → Panel de marca |

## Pantallas

| Pantalla | Propósito | Prioridad |
|---|---|---|
| Home | Propuesta de valor, categorías y destacados | MVP |
| Registro e inicio de sesión | Acceso con consentimiento claro | MVP |
| Catálogo | Búsqueda, filtros y orden por menor huella | MVP |
| Detalle de producto | Desglose de huella, fuente, confianza y certificaciones | MVP |
| Carrito | Huella del pedido y swap | MVP |
| Checkout y confirmación | Pago de prueba e impacto evitado | MVP |
| Eco-Copilot | Chat con tarjetas, fuentes y acciones | MVP |
| Dashboard de impacto | Métricas acumuladas y evolución | MVP |
| Mis pedidos | Historial con huella | MVP |
| Panel de marca | Productos, inventario y métricas | MVP básico |
| Metodología | Cómo se calcula la huella | MVP básico |
| Aprende | Contenido educativo | MVP básico |
| Comparador, Eco-wallet | Extras | Extra |

## Sistema visual (propuesta)

| Elemento | Propuesta |
|---|---|
| Tipografía | Manrope, con sans-serif de respaldo |
| Color base | Grises cálidos y blanco; un solo acento verde apagado |
| Badges de impacto | Bajo: verde apagado · Medio: arena · Alto: gris oscuro · Compensado: azul apagado. **Siempre con texto**, no solo color |
| Espaciado | Escala de 4 px |
| Radios | Suaves y consistentes |
| Iconos | Un solo set de líneas |

Los valores exactos (hex, tamaños) se fijan en Figma como tokens y se replican en el código.

## Accesibilidad

WCAG: contraste suficiente, navegación por teclado, etiquetas en formularios, textos alternativos y que el color nunca sea el único portador de significado.

## Rendimiento y sostenibilidad digital

Imágenes comprimidas, carga diferida, páginas principales en menos de 2 segundos y modo oscuro opcional.

## Entregables de diseño

Flujos y pantallas conectadas en Figma, tokens, estilos de texto y componentes. **PENDIENTE:** crear el archivo de Figma.
