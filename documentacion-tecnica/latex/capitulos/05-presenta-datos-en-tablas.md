# 05 · Presenta datos en tablas

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](04-organiza-secciones-y-tipografia.md) · [Siguiente tema](../PLAN-MAESTRO.md)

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

**Resultado esperado:** La tabla tiene tres columnas y dos filas de datos. La primera fila muestra Lechuga, 6 y 8; los números quedan alineados a la derecha. El párrafo dice «tabla 1» y el título empieza por «Tabla 1».

## ¿Cuándo usarlo?

Cuando las columnas son comparables y compactas. Para textos largos, considera una columna de ancho fijo `p{...}`; no reduzcas la letra como primer recurso.

### Practica y comprueba

Agrega la fila `Tomate`, 3 y 5. Después añade una columna `Cambio` con la diferencia entre las dos semanas. Mantén números y encabezados alineados.

Calcula en papel el cambio para los cultivos originales y el tomate. Antes de compilar, cuenta cuántas letras de alineación y cuántos separadores por fila necesitas ahora.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: `pdflatex` está presente en el entorno de revisión, pero no se encontró la clase `article` ni un formato utilizable.

[Documentación del Proyecto LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: capítulo 5](https://goalkicker.com/LaTeXBook/)
