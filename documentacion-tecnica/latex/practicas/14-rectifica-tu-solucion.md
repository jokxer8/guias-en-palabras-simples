# Rectifica tu solución · 14

[Volver al enunciado](../capitulos/14-practica-intermedia-informe-con-tabla-formula-y-citas.md)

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

## Rectificación de los tres retos

### Fácil · Informe breve

Total 18, promedio 6; tabla y expresión coherentes.

### Intermedia · Revisión de valor

Total 27, promedio 9; referencias resueltas tras pasadas.

### Difícil · Auditoría de informe

24/3=8; tras cambio 27/3=9. Limita conclusión a visitas, no personas únicas.

Contrasta el criterio, no una coincidencia literal de código. Comprueba otra variante antes de marcar resuelta la práctica; registro y compilación reales siguen pendientes.
