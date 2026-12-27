# 05 · Presenta datos en tablas

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](04-organiza-secciones-y-tipografia.md) · [Siguiente](06-escribe-formulas-que-se-puedan-leer.md)

## Recupera y prepara

Recuerda alineación textual y numérica. Cuenta columnas y separadores antes de crear tabla. Responde antes de consultar el ejemplo.

`\renewcommand{\tablename}{Tabla}` redefine el rótulo de la tabla. `~` crea un espacio no separable; `\centering` centra y `\hline` traza una línea. Una tabla con cuatro columnas necesita tres separadores en cada fila.

## De qué trata este capítulo

En la huerta, las lechugas pasan de 6 a 8 y los rábanos de 4 a 5. Una tabla permite comparar las semanas sin leer cada cifra dentro de un párrafo. `tabular` construye la cuadrícula: `lrr` pide tres columnas, la primera a la izquierda y las dos restantes a la derecha. `&` separa celdas y `\\` cierra la fila. `table` permite colocar y titular la tabla; `\caption` da el título, `\label` crea su identificador y `\ref` usa ese identificador para mostrar su número.

## ¿Por qué?

Cuando comparas cantidades de varias semanas, una lista obliga a recorrer los números uno por uno. Una tabla los pone en la misma columna.

## ¿Para qué?

Organizar filas con `tabular`, alinear números a la derecha y dar título y referencia a la tabla.

## ¿Cómo?

![Define las columnas → Separa las celdas → Comprueba la alineación](../assets/05-recorrido.svg)

La opción `[htbp]` propone posibles posiciones, no fija una. Coloca `\label` después de `\caption`. Guarda `huerta-05.tex` en UTF-8 y compílalo dos veces con `pdflatex -halt-on-error huerta-05.tex` para resolver la referencia.

**Antes de probarlo:** Lee «Lechuga & 6 & 8» como tres celdas: el cultivo, la primera semana y la segunda. La cuadrícula y la referencia son dos partes distintas; la referencia necesita la segunda compilación.

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\renewcommand{\tablename}{Tabla}
\begin{document}
Los conteos aparecen en la tabla~\ref{tab:huerta}.
\begin{table}[htbp]
\centering
\caption{Conteo de plantas en dos semanas}
\label{tab:huerta}
\begin{tabular}{lrr}
\hline
Cultivo & Semana 1 & Semana 2 \\
\hline
Lechuga & 6 & 8 \\
Rábano  & 4 & 5 \\
\hline
\end{tabular}
\end{table}
\end{document}
```

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

La tabla tiene tres columnas y dos filas de datos. La primera fila muestra Lechuga, 6 y 8; los números quedan alineados a la derecha. El párrafo dice «tabla 1» y el título empieza por «Tabla 1».

</details>

## ¿Cuándo usarlo?

Cuando las columnas son comparables y compactas. Para textos largos, considera una columna de ancho fijo `p{...}`; no reduzcas la letra como primer recurso.

### Ensayo guiado: modifica y comprueba

Agrega la fila `Tomate`, 3 y 5. Después añade una columna `Cambio` con la diferencia entre las dos semanas. Mantén números y encabezados alineados.

Calcula en papel el cambio para los cultivos originales y el tomate. Antes de compilar, cuenta cuántas letras de alineación y cuántos separadores por fila necesitas ahora.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Conteo de cajas

Construye tabla Producto/Unidades para lápices 8, gomas 3. Entrega fuente y comprobación de 2 columnas, una separación por fila.

### Intermedia · Comparación de inventario

Tabula cajas: A pasa 4 a 6 y B de 9 a 7; añade Cambio. Entrega cuatro columnas y referencia que se resuelva.

### Difícil · Columna extra y referencia rota

Una tabla tiene tres columnas declaradas y una fila con cuatro celdas. Además el texto cita una clave distinta. Diagnostica por separado y corrige sin perder números.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Diseña tabla dos columnas Producto/Cantidad para Tiza 3, Regla 4. Cuántos & por fila? Explica por qué el número de separadores depende de las columnas.
- **7 días:** Bosqueja una tabla de tres columnas Nombre/Unidad/Total con Lápiz/2/6 y Regla/1/4. Elige alineaciones y cuenta separadores de cada fila.
- **30 días:** Una fila de tabla tiene cuatro celdas cuando caben tres y el log señala exceso de alineación. Corrige únicamente esa fila y prueba que las otras mantienen su contenido.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-05).

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: `pdflatex` está presente en el entorno de revisión, pero no se encontró la clase `article` ni un formato utilizable.

[Documentación del Proyecto LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: capítulo 5](https://goalkicker.com/LaTeXBook/)

**Siguiente:** [Siguiente · capítulo 06](06-escribe-formulas-que-se-puedan-leer.md) cuando hayas terminado las prácticas.
