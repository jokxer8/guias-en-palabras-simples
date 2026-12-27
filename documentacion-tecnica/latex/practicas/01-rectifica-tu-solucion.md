# 01 · Rectifica tu solución

[Capítulo](../capitulos/01-compila-tu-primer-pdf.md) · [Pistas](01-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Aviso</summary>

Guarda aviso.tex en la carpeta de prueba, con las mismas piezas que el ejemplo:
~~~latex
\documentclass{article}
\usepackage[T1]{fontenc}
\begin{document}
\section{Horario}
Abre a las nueve.
\end{document}
~~~
El título es Horario y párrafo Abre a las nueve; las barras y llaves no son visibles. Con el motor disponible ejecuta la orden del capítulo usando aviso.tex. Si falta salida, inspecciona primer error de compilación y ruta.

</details>

<details>
<summary>Intermedia · Ficha</summary>

Antes Materiales, después Recursos; «Lápices útiles» intacta. Si desaparece tilde, revisa UTF-8 y codificación de fuente del ejemplo. No confundas PDF anterior con nuevo.

</details>

<details>
<summary>Difícil · Diagnóstico</summary>

Primera: fuente truncada, falta `\end{document}`; añade esa línea al final de una copia de nota.tex y comprueba el código de salida de la compilación. Segunda: no cambies la fuente para que coincida con el PDF antiguo. Comprueba la ruta de la carpeta nueva, compila allí aviso.tex y abre ese aviso.pdf; su sección debe ser Horario, no Materiales. Si el motor no existe, documenta ambos pasos sin afirmar que generaste el PDF. Nunca sobrescribas originales.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

Solo cambia la frase. Si se rompe la compilación, revisa primero el mensaje que señala la línea del error; no confundas un PDF anterior con una compilación nueva.

Si no coincide, vuelve al ejemplo inicial y verifica el contexto antes de repetir el cambio.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
