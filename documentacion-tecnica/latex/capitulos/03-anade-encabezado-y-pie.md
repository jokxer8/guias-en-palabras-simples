# 03 · Añade encabezado y pie

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](02-prepara-la-portada-de-tu-primer-informe.md) · [Siguiente tema: secciones y tipografía](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Para que alguien encuentre una observación en tu informe de huerta, quieres que todas las páginas se identifiquen arriba y se numeren abajo. Un paquete añade herramientas: `\usepackage{fancyhdr}` las carga y `\pagestyle{fancy}` activa su estilo. `\fancyhead` escribe arriba, `\fancyfoot` abajo y `\thepage` da el número de la página actual. `[L]`, `[C]` y `[R]` indican izquierda, centro y derecha.

## ¿Por qué?
En un informe de varias páginas, el encabezado ayuda a reconocer el documento y el pie facilita indicar qué página hay que revisar.

## ¿Para qué?
Repetir el nombre del proyecto arriba y numerar las páginas automáticamente con `\thepage`.

## ¿Cómo?
![Escoge el estilo → Define posiciones → Compara dos páginas](../assets/03-recorrido.svg)

Si falta `fancyhdr.sty`, necesitas el paquete `fancyhdr` en tu distribución.

Guarda el código como `huerta-03.tex` en UTF-8. Si tienes pdfLaTeX, compílalo desde esa carpeta con `pdflatex -halt-on-error huerta-03.tex` y abre el PDF.

**Antes de probarlo:** Predice qué textos se repetirán y qué cifra cambiará. En el archivo, `\fancyhf{}` limpia los campos anteriores y `\newpage` fuerza otra página para que puedas comparar.

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\usepackage{fancyhdr}
\setlength{\headheight}{15pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{Huerta escolar}
\fancyhead[R]{Seguimiento}
\fancyfoot[C]{\thepage}
\begin{document}
\section{Semana 1}
Plantamos seis lechugas.
\newpage
\section{Semana 2}
Medimos su crecimiento.
\end{document}
```

**Resultado esperado:** Dos páginas con Huerta escolar a la izquierda y Seguimiento a la derecha del encabezado. El pie centrado muestra 1 y 2 respectivamente.

## ¿Cuándo usarlo?
Cuando debas revisar o citar páginas de un informe. Un estilo de página afecta encabezados y pies, no el formato interno de las secciones. La portada puede tener otro estilo.

### Practica y comprueba
Conserva el nombre del proyecto a la izquierda, quita Seguimiento y mueve el número de página a la derecha. Comprueba que el número cambie de 1 a 2.

Dibuja el nuevo encabezado y el pie antes de programar. Decide qué instrucción borrar y qué letra cambiar para mover el número.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** Revisión documental; compilación de los ejemplos pendiente.

[fancyhdr: ficha y manual del autor](https://ctan.org/pkg/fancyhdr) · [Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: temario, capítulo 3](https://goalkicker.com/LaTeXBook/)

[04 · Organiza secciones y tipografía →](04-organiza-secciones-y-tipografia.md)
