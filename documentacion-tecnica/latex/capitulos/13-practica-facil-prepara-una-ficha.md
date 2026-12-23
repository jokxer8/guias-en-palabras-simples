# 13 · Práctica fácil: prepara una ficha reproducible

Ya sabes convertir texto fuente en un PDF. Una biblioteca necesita una ficha de lectura corta que se pueda reconstruir y revisar. En esta primera práctica integral vas a combinar decisiones de formato, contenido y comprobación.

## Antes de empezar

Recuerda que `\documentclass{article}` elige un documento normal; las llaves contienen argumentos; `\begin{document}` y `\end{document}` delimitan su contenido. `\section{...}` da un título a una sección; `\textbf{...}` marca negrita, `$...$` encierra una expresión matemática en una línea, y `\begin{tabular}{lr}` crea una tabla con una columna alineada a la izquierda y otra a la derecha. `&` separa columnas, `\\` termina una fila. `\cite{...}` señala una referencia por clave; `thebibliography` almacena la lista y `\bibitem{...}` crea una referencia. El argumento `{9}` reserva ancho para una etiqueta de una cifra. `\LaTeX` imprime el nombre compuesto. Crea archivos solo en la carpeta de práctica. `\'` pone una tilde sobre la letra siguiente; las llaves vacías tras `\LaTeX` separan el comando del resto del texto.

![Planifica una ficha → Escribe y compila → Verifica contenido](../assets/13-recorrido.svg)

## ¿Por qué?

Comprobar que sabes preparar un documento sin depender de una plantilla terminada.

## ¿Para qué?

Integrar formato, tabla, cálculo y referencia con una salida que otra persona pueda reproducir.

## ¿Cómo?

Para repasar una parte del recorrido, guarda en el editor `ficha.tex` y anticipa qué números aparecerán:

```latex
\documentclass{article}
\begin{document}
\section{Ficha de lectura}
\textbf{Registro:} Lecturas del mes.
\begin{tabular}{lr}
Mes & Libros\\
Enero & 2\\
Febrero & 3\\
\end{tabular}

Total: $2+3=5$. Consulta: \cite{latex}.
\begin{thebibliography}{9}
\bibitem{latex} The \LaTeX{} Project. Documentaci\'on.
\end{thebibliography}
\end{document}
```

La orden `latexmk -pdf ficha.tex` del capítulo 11 coordina la compilación y las referencias. Debes ver una ficha, una tabla 2/3, la igualdad 2+3=5 y una cita resuelta. Si ves signos de interrogación en la cita, revisa la clave y las pasadas. Si falta latexmk o pdfLaTeX, registra compilación pendiente. No confundas un archivo fuente escrito con un PDF construido.

## ¿Cuándo usarlo?

Al entregar un documento corto y querer evaluar el proceso completo antes de preparar un informe mayor.

## Practica y comprueba

Resuelve estos retos sobre una ficha de préstamos nueva, sin copiar la ficha completa.

| Reto | Bloques que recupera | Evidencia |
|---|---|---|
| F1 | 01–04: documento, portada sencilla, encabezados, texto | Título «Ficha de préstamos» y dos secciones |
| F2 | 05–07: tablas, fórmulas, citas | Lunes 4, martes 1 y total correcto; cita a documentación oficial |
| F3 | 08–11: formato reutilizable, gráfica, presentación y entrega | Describe qué formato repetirías, bosqueja dos barras, una diapositiva y escribe un README con comando y PDF |
| F4 | 12: extensión musical | Decide si se necesita partitura, justifica sin instalarla |

Entrega el .tex y el PDF si puedes compilar, más tu README y bocetos. La gráfica y la diapositiva son bocetos en esta práctica fácil, no una compilación adicional.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: no se ejecutó el ejemplo en una distribución TeX.

[Referencia técnica](https://www.latex-project.org/help/documentation/) · [Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/).

[← Anterior](12-explora-la-notacion-musical.md) · [Siguiente →](14-practica-intermedia-informe-con-tabla-formula-y-citas.md)
