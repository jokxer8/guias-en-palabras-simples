# 04 · Organiza secciones y tipografía

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](03-anade-encabezado-y-pie.md) · [Siguiente](05-presenta-datos-en-tablas.md)

## ¿Por qué?

Si todos los títulos se parecen al resto del texto, cuesta encontrar un resultado en un informe de varias páginas.

## ¿Para qué?

Distinguir la jerarquía del documento (`\section`, `\subsection`) del énfasis dentro de una frase (`\textbf`, `\emph`).

## ¿Cómo?

![Ordena el contenido → Marca la jerarquía → Compila y compara](../assets/04-recorrido.svg)

Usa una sección para cada bloque principal y una subsección para dividirlo. No escribas manualmente los números. `\section*` crea un encabezado sin número y no lo añade automáticamente al índice. Guarda el ejemplo como `huerta-04.tex` en UTF-8 y compílalo dos veces con `pdflatex -halt-on-error huerta-04.tex`: la segunda pasada incorpora el índice que la primera escribió.

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\begin{document}
\tableofcontents
\section{Huerta escolar}
\subsection{Siembra}
Plantamos \textbf{seis lechugas} en dos bandejas.
\subsection{Riego}
Anotamos el riego al \emph{final de cada día}.
\section*{Agradecimientos}
Gracias al equipo de aula.
\end{document}
```

**Resultado esperado:** El PDF muestra `1 Huerta escolar`, `1.1 Siembra` y `1.2 Riego` en el índice y en el cuerpo; «Agradecimientos» no se numera ni aparece en el índice. «seis lechugas» se ve en negrita y el énfasis aparece en cursiva en este párrafo.

## ¿Cuándo usarlo?

Al ampliar un informe, manual o trabajo universitario; emplea `\emph` para expresar importancia y reserva la negrita para indicar un dato que se debe localizar rápidamente.

### Practica y comprueba

Añade una sección principal `Resultados`, una subsección `Medición` debajo y una nota final sin numeración. Compila dos veces y compara cuerpo e índice.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: `pdflatex` está presente en el entorno de revisión, pero no se encontró la clase `article` ni un formato utilizable.

[Documentación del Proyecto LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: capítulo 4](https://goalkicker.com/LaTeXBook/)
