# 03 · Rectifica tu solución

[Capítulo](../capitulos/03-anade-encabezado-y-pie.md) · [Pistas](03-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Club</summary>

En ambas, Club arriba izquierda, 1 y 2 abajo centro según contador inicial. Si sale 1 fijo en ambas, reemplaza literal por \thepage.

</details>

<details>
<summary>Intermedia · Bitácora</summary>

1,2,3 en pie izquierdo y Estación en encabezado derecho. Si número no cambia, comprueba uso de thepage y que haya páginas reales.

</details>

<details>
<summary>Difícil · Inconsistencias</summary>

Nombre solo en campo solicitado y números consecutivos. Si nombre aún doble, inspecciona otras declaraciones; si números fijos, busca literales. No cambies contenidos para corregir estilo.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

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

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
