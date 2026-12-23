# 15 · Práctica avanzada: entrega reproducible más presentación

Una organización ficticia presenta cifras de un taller y necesita dos entregables: un informe detallado y diapositivas coherentes. Si alguien cambia una cifra, no debería tener que buscarla manualmente en dos documentos. Aprenderás a compartir datos fuente y comprobar la entrega desde una carpeta nueva.

## Antes de empezar

Recupera [portadas](02-prepara-la-portada-de-tu-primer-informe.md), [formatos reutilizables](08-reutiliza-formato-y-numera-fichas.md), [gráficas](09-dibuja-una-grafica-con-tus-datos.md), [Beamer](10-crea-una-diapositiva-y-planea-un-poster.md) y [compilación](11-compila-y-documenta-una-herramienta.md). `\newcommand{\Nombre}{valor}` define un comando cuyo texto puede reutilizarse. Cada llave delimita un argumento y la barra invertida empieza el nombre. `\input{datos.tex}` incorpora el contenido de otro archivo; no se compila ese archivo por separado. `\documentclass{beamer}` selecciona el formato de presentación. `\begin{frame}{Título}` inicia una diapositiva y `\end{frame}` la cierra. `\textbf` destaca texto. `{}` después de un comando separa el nombre y permite conservar el espacio. `\usepackage{pgfplots}` carga el paquete de gráficas y `\pgfplotsset{compat=1.18}` selecciona reglas de compatibilidad. No lo confundas con una instalación; el paquete debe estar disponible. El entorno `tikzpicture` contiene el dibujo y `axis` configura sus ejes. En `axis`, las opciones entre corchetes se separan por comas: `ybar` dibuja barras y `symbolic x coords={A,B}` define etiquetas. `xtick=data` muestra los puntos del eje horizontal. `\addplot coordinates {(A,6) (B,9)};` indica pares etiqueta-valor entre paréntesis; el punto y coma termina la orden. Para compartir las cifras también en la gráfica, `\addplot` puede recibir los valores desde comandos, aunque el caso mínimo siguiente no necesita gráfica. `article`, secciones, fórmulas y bibliografía ya se explicaron en capítulos anteriores.

![Separa fuentes → Compila dos salidas → Contrasta evidencias](../assets/15-recorrido.svg)

## ¿Por qué?

Dos copias manuales de una misma cifra favorecen inconsistencias. Una fuente común y un registro de compilación hacen comprobable la entrega.

## ¿Para qué?

Preparar un informe y una presentación que otra persona pueda reconstruir sin datos privados ni servicios de pago.

## ¿Cómo?

Ejemplo reducido. En una carpeta vacía crea tres archivos con el editor. Antes de compilarlos, predice qué número aparecerá en ambos PDFs. El primer archivo solo contiene valores. El signo `%` introduce un comentario hasta el final de la línea; sirve aquí para identificar el archivo.

```latex
% datos.tex
\newcommand{\AsistentesA}{6}
\newcommand{\AsistentesB}{9}
```

En `informe.tex`:

```latex
\documentclass{article}
\input{datos.tex}
\begin{document}
\section{Taller de práctica}
\begin{tabular}{lr}
Grupo & Asistencias\\
A & \AsistentesA\\
B & \AsistentesB\\
\end{tabular}

Total: $\AsistentesA+\AsistentesB=15$.
\end{document}
```

En `presentacion.tex`:

```latex
\documentclass{beamer}
\input{datos.tex}
\begin{document}
\begin{frame}{Resultados del taller}
Grupo A: \AsistentesA{} asistencias.

Grupo B: \AsistentesB{} asistencias.
\end{frame}
\end{document}
```

Desde la terminal ejecuta `latexmk -pdf informe.tex` y `latexmk -pdf presentacion.tex`. Espera dos PDFs (uno por archivo principal), con 6 y 9. Cambia A a 8 en datos.tex y corrige el total en informe.tex: 8+9=17. Recompila los dos. La fuente común sustituye valores, pero no calcula el resultado. Comprueba que el informe no conserve el 15 anterior. Si falta beamer, latexmk o algún paquete, anota el error y no presentes un resultado como construido. Guarda los tres archivos, un README con órdenes, versión de la distribución y lista de comprobaciones, más los PDFs solo si se obtuvieron. Repite en otra carpeta vacía copiando los fuentes y no los archivos auxiliares; comprueba visualmente que ambos documentos muestran los valores correctos. No exijas hashes PDF idénticos: pueden variar por metadatos.

## ¿Cuándo usarlo?

Al entregar trabajos académicos, materiales docentes o informes que acompañan una presentación y deben poder actualizarse.

## Practica y comprueba

Una biblioteca organiza dos jornadas: 14 préstamos en la primera y 16 en la segunda. Diseña desde cero una entrega que incluya una portada, tabla, cálculo del promedio, gráfica de barras y una cita técnica en el informe; añade una presentación de dos diapositivas (contexto y resultados). Guarda las cantidades como fuente común. Cambia la segunda jornada a 20, actualiza la fórmula, gráfica y presentación, y documenta las diferencias. Usa el mismo valor de forma explícita en la gráfica si no consigues reutilizarlo mediante comandos; registra el control para evitar discrepancias. Decide si la extensión musical del capítulo 12 aporta algo; no la instales para este caso. Entrega README con estructura, comandos, entorno y resultados, verifica reconstrucción desde otra carpeta sin archivos auxiliares. Si no tienes distribución, entrega fuentes y lista de pruebas pendientes, no PDFs inexistentes. No publiques fuentes del libro ni datos reales.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: no se ejecutaron los ejemplos en una distribución TeX.

[Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [Beamer](https://ctan.org/pkg/beamer) · [latexmk](https://ctan.org/pkg/latexmk) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/).

[← Anterior](14-practica-intermedia-informe-con-tabla-formula-y-citas.md) · [Volver al índice →](README.md)
