# 03 · Rectifica tu solución

[Capítulo](../capitulos/03-anade-encabezado-y-pie.md) · [Pistas](03-pistas.md)

Una solución posible:

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\usepackage{fancyhdr}
\setlength{\headheight}{15pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{Huerta escolar}
\fancyfoot[R]{\thepage}
\begin{document}
\section{Semana 1}
Plantamos seis lechugas.
\newpage
\section{Semana 2}
Medimos su crecimiento.
\end{document}
```

**Comprueba:** Conserva el nombre del proyecto a la izquierda, quita Seguimiento y mueve el número de página a la derecha. Comprueba que el número cambie de 1 a 2.
