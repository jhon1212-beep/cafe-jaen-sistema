# Diseño de la interfaz (v3 «Niebla & salvia»)

Fondos suaves, verde salvia como color principal y texto verde muy oscuro: una app agrotech
presentable y tranquila, sin perder la lectura al sol. Reemplaza al diseño v2 «Cosecha»
(amarillo y lima). Cada color sigue teniendo **un solo significado** y ningún estado depende
solo del color: siempre va con ícono o texto («▲ Subió», «Bolsa cerrada (feriado en EE. UU.)»).

| Nombre | Hex | Uso |
|---|---|---|
| Fondo (bg) | `#F5F7F2` | Fondo de las pantallas |
| Superficie | `#FFFFFF` | Tarjetas, campos y pastillas |
| Tinta (ink) | `#19372E` | Texto principal y títulos |
| Secundario (muted) | `#60746A` | Texto de apoyo |
| Primario | `#315D4C` | Bloque del precio de la bolsa, botones, opción elegida |
| Suave (soft) | `#E4EFE7` | Bloque del precio estimado en Jaén, chips |
| Acento | `#C69B61` | Detalles cálidos (café); barra de rango del pronóstico en tono claro |
| Cálido (warm) | `#FAF0DE` | Avisos y condición de referencia |
| Borde | `#DBE6DC` | Bordes y separadores |
| Positivo | `#267451` | Sube, bolsa abierta |
| Negativo | `#AA534C` | Baja, errores |
| Información | `#416F86` | «Esperar», enlaces y foco del teclado |
| Navegación | `#284D40` | Barra inferior (celular) y menú lateral (PC) |

En `styles.css` se conservan los nombres de las variables v2 (`--espresso`, `--grano`…) pero
apuntan a estos tonos, para no reescribir cada regla.

## Contraste (WCAG 2.1, calculado con la fórmula de luminancia relativa)

| Combinación | Contraste | Nivel |
|---|---|---|
| Tinta sobre Fondo (texto general) | 11,96 : 1 | AAA |
| Secundario sobre Fondo | 4,63 : 1 | AA |
| Secundario sobre Superficie | 5,00 : 1 | AA |
| Blanco sobre Primario (botones, precio de la bolsa) | 7,50 : 1 | AAA |
| Texto de la barra inferior sobre Navegación | 7,38 : 1 | AAA |
| Primario sobre Superficie (pestaña activa) | 7,50 : 1 | AAA |
| Positivo sobre su pastilla clara («Subió») | 4,93 : 1 | AA |
| Negativo oscuro `#8F3F39` sobre su pastilla clara («Bajó») | 5,93 : 1 | AA |
| Información sobre Superficie (enlaces) | 5,46 : 1 | AA |
| Tinta sobre Cálido (avisos) | 11,42 : 1 | AAA |
| Opciones del selector `#4C6157` sobre `#EAF1EC` | 5,80 : 1 | AA |

## Pantallas adaptables

- **Celular (360–430 px):** una columna, barra inferior flotante de 52 px por botón, ningún
  desplazamiento horizontal.
- **Tablet vertical (640 px en adelante):** más aire entre bloques.
- **PC y tablet horizontal (1024 px en adelante):** menú lateral fijo con «General» y, para el
  equipo, «Administración»; sin barra inferior. En «Precio» la bolsa y el estimado en Jaén van
  lado a lado; en «Equipo → Precios» el formulario y lo anotado van en dos columnas; el ingreso
  y el registro muestran la portada a la izquierda y el formulario a la derecha.

## Tipografía

- **Bricolage Grotesque** (variable): títulos, precios y veredictos. Expresiva y con números
  grandes muy legibles.
- **Atkinson Hyperlegible Next** (variable): todo el texto. Creada por el Braille Institute para
  personas con baja visión; distingue bien 0/O, 1/l/I y 5/S al leer precios al sol.

Ambas van **dentro de la app** (paquetes `@fontsource-variable`) y se guardan para usarse sin
conexión. Ningún texto baja de 16 px (PA-09-1).

## Movimiento (Framer Motion)

| Animación | Cuándo | Por qué |
|---|---|---|
| Entrada escalonada de los bloques | Al abrir «Precio» | El único momento coreografiado: muestra el orden de lectura |
| Dígitos que ruedan + destello | Al llegar un precio nuevo | Hace visible el cambio sin recargar (HU03) |
| Línea del día que se dibuja | Al abrir «Precio» | Muestra la tendencia de hoy de un vistazo |
| Pastilla deslizante | Al tocar la barra inferior o un selector | Indica qué se eligió |
| Veredicto con impulso e ícono que gira | Al calcular «¿Vendo?» | Confirma la respuesta |
| Barras de rango que crecen | Al abrir «7 días» | Lee el rango del pronóstico |
| Burbujas y «escribiendo…» | En el asesor | Muestra que la pregunta se está respondiendo |
| Bloques de carga con brillo | Mientras llegan datos | Evita pantallas en blanco |

Si el celular tiene activado «reducir movimiento», todo esto se desactiva
(`MotionConfig reducedMotion="user"` y `prefers-reduced-motion` en CSS).
