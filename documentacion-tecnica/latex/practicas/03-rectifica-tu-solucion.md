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

## Rectificación de los tres retos

### Fácil · Informe de club

Activa fancy, limpia campos y usa thepage; página 1 y 2.

### Intermedia · Bitácora de tres días

Texto fijo a derecha, números 1–3 a izquierda; no escribas números literales.

### Difícil · Encabezados inconsistentes

Limpia campos antes de redefinir y usa contador automático. Compara las dos páginas.

Contrasta el criterio, no una coincidencia literal de código. Comprueba otra variante antes de marcar resuelta la práctica; registro y compilación reales siguen pendientes.
