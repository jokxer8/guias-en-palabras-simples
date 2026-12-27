# Rectifica tu solución · 15

[Volver al enunciado](../capitulos/15-practica-avanzada-entrega-reproducible-y-presentacion.md)

Primera versión: 30 préstamos en total, promedio 15. Segunda: 34 y 17. Una estructura válida es datos.tex, informe.tex, presentacion.tex y README.md.

```latex
% datos.tex (versión inicial)
\newcommand{\Primera}{14}
\newcommand{\Segunda}{16}
\newcommand{\Promedio}{15}
```

```latex
% informe.tex
\documentclass{article}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\input{datos.tex}
\title{Informe de préstamos}
\author{Equipo de práctica}
\date{}
\begin{document}
\maketitle
\section{Informe de préstamos}
\begin{tabular}{lr}
Jornada & Préstamos\\
Primera & \Primera\\
Segunda & \Segunda\\
\end{tabular}
\[
\frac{\Primera+\Segunda}{2}=\Promedio
\]
\begin{tikzpicture}
\begin{axis}[ybar,symbolic x coords={A,B},xtick=data]
\addplot coordinates {(A,14) (B,16)};
\end{axis}
\end{tikzpicture}

El informe sigue la documentación de \LaTeX{} \cite{latex}.
\begin{thebibliography}{9}
\bibitem{latex} The LaTeX Project. Core Documentation.
\texttt{latex-project.org/help/documentation/}
\end{thebibliography}
\end{document}
```

La portada utiliza `\title`, `\author`, `\date{}` (sin fecha) y `\maketitle` del capítulo 02. La gráfica anterior usa cifras explícitas de forma intencional: cuando la segunda cambia, modifica también la coordenada B a 20 y comprueba visualmente. El entorno tikzpicture da soporte al dibujo, axis configura ejes. 

```latex
% presentacion.tex
\documentclass{beamer}
\input{datos.tex}
\begin{document}
\begin{frame}{Contexto}
Dos jornadas de préstamos. Datos ficticios.
\end{frame}
\begin{frame}{Resultados}
Primera jornada: \Primera{} préstamos.

Segunda jornada: \Segunda{} préstamos.

\textbf{Promedio: \Promedio}
\end{frame}
\end{document}
```

En la segunda versión cambia Segunda a 20, Promedio a 17 y la coordenada B a 20. El README debe contener los requisitos de latexmk/pdfLaTeX, pgfplots y Beamer, versión real, órdenes de compilación de ambos documentos, los valores esperados y los resultados observados. No se necesita música. Las pruebas aún no se han ejecutado aquí; no marques la compilación como superada hasta que haya PDFs reconstruidos y revisados.

## Rectificación de los tres retos

### Fácil · Dos salidas simples

Ambos muestran 4 y 7, después 5 y 7; total cambia 11→12 si se imprime.

### Intermedia · Informe coherente

Media 12→13; total 24→26. Todas las representaciones deben coincidir.

### Difícil · Reconstrucción independiente

Fuentes 9/15: suma 24, media 12; recompila en carpeta nueva, coteja ambas salidas. No afirmar éxito si faltan clases.

Contrasta el criterio, no una coincidencia literal de código. Comprueba otra variante antes de marcar resuelta la práctica; registro y compilación reales siguen pendientes.
