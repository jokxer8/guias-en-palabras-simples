# 14 · Rectifica tu solución

[Capítulo](../capitulos/14-practica-intermedia-informe-con-tabla-formula-y-citas.md) · [Pistas](14-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Promedio</summary>

Promedio 6 visitas por sesión. Si total 18 se muestra como promedio, revisa denominador.

</details>

<details>
<summary>Intermedia · Revisión</summary>

Inicial 6, nuevo 9. Si tabla muestra 12 pero promedio continúa 6, detecta dato derivado antiguo; referencias deben resolver.

</details>

<details>
<summary>Difícil · Auditoría</summary>

Media 8 y después 9; 12 era máximo, no media. No infieras personas únicas sin datos de identidad. Coteja tabla y texto.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

La primera suma es 5+7+12=24 y el promedio 24/3=8. El segundo caso da 5+10+12=27, promedio 9. Una solución original puede ser:

```latex
\documentclass{article}
\begin{document}
\section{Préstamos deportivos}
Consulta la tabla \ref{tab:prestamos}.
\begin{table}
\centering
\caption{Préstamos registrados}
\label{tab:prestamos}
\begin{tabular}{lr}
Día & Préstamos\\
\hline
Jueves & 5\\
Viernes & 7\\
Sábado & 12\\
\end{tabular}
\end{table}
\section{Resultado}
\[
\frac{5+7+12}{3}=8
\]
Promedio diario: 8. No representa personas distintas.
La composición sigue la documentación de \LaTeX{} \cite{guia}.
\begin{thebibliography}{9}
\bibitem{guia} The LaTeX Project. Core Documentation.
\texttt{latex-project.org/help/documentation/}
\end{thebibliography}
\end{document}
```

Luego modifica la fila del viernes a 10, escribe 27/3=9 en la explicación y ajusta la fracción. Una gráfica de barras puede representar los tres días; una diapositiva debe mostrar el indicador 9 y la base de tres observaciones. Comprueba que el título, tabla, cálculo y cita se leen bien, y que la referencia a la tabla no es un signo de interrogación. Compilación pendiente de ejecutar; son resultados esperados, no una certificación de PDF generado.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
