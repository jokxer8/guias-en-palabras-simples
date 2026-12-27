# 14 · Práctica intermedia: informe con tabla, fórmula y citas

Una pequeña biblioteca quiere saber si está aprovechando su sala de lectura. Una cifra sin contexto no basta: el informe debe dejar claro qué se contó y cómo se obtuvo el promedio. Trabajarás con datos inventados y una referencia técnica, no con datos de usuarios.

## Recupera y prepara

Recuerda promedio, tabla, referencia y fuente ficticia. Predice resultado numérico a mano. Responde antes de consultar el ejemplo.

Una media de observaciones con igual peso es suma dividida entre cantidad. Reporta el contexto y limitaciones; LaTeX solo compone la expresión.

## Antes de empezar

Retoma la [tabla del capítulo 05](05-presenta-datos-en-tablas.md), las [fórmulas](06-escribe-formulas-que-se-puedan-leer.md) y las [referencias](07-cita-y-comprueba-referencias.md). Un promedio se obtiene sumando las observaciones y dividiendo entre su cantidad; aquí cada día tiene igual peso. `$...$` delimita matemáticas en una línea, mientras `\[...\]` las presenta en una línea aparte. `\frac{numerador}{denominador}` usa dos grupos entre llaves. La barra invertida inicia un comando; `{...}` delimita sus argumentos. `\begin{tabular}{lr}` prepara dos columnas: izquierda para texto y derecha para números, `&` separa valores y `\\` termina la fila. `\hline` dibuja una línea horizontal. `\caption{...}` titula una tabla dentro de `table`; `\label{...}` le asigna una clave y `\ref{...}` recupera su número. Escribe label después de caption, porque el contador se actualiza allí.

El ejemplo usa `article` para informes. `table` puede desplazarse para aprovechar el espacio de la página; `\centering` centra su contenido. `\section` organiza títulos y `\cite{latex}` referencia la entrada `\bibitem{latex}` dentro de `thebibliography`; el 9 indica una etiqueta de una cifra. `\texttt{...}` distingue un texto de estilo de código. `\LaTeX{}` imprime el nombre y las llaves vacías evitan que se pierda el espacio posterior. Guarda en UTF-8. La terminal recibe las órdenes de compilación, no el texto LaTeX.

![Ordena mediciones → Calcula y documenta → Comprueba las citas](../assets/14-recorrido.svg)

## ¿Por qué?

Una tabla sin interpretación deja al lector adivinando; una fórmula permite repetir el cálculo y una referencia muestra de dónde procede una técnica.

## ¿Para qué?

Construir un informe breve que relaciona observaciones, indicador y explicación, con referencias internas y bibliografía resueltas.

## ¿Cómo?

Predice el total y promedio de 8, 12 y 10 visitas antes de crear `informe.tex` en una carpeta de práctica. Escribe el título, rellena la tabla, añade el cálculo y luego cita la fuente de la herramienta.

```latex
\documentclass{article}
\begin{document}
\section{Uso de la sala}
La tabla \ref{tab:visitas} contiene datos ficticios.
\begin{table}
\centering
\caption{Visitas por día}
\label{tab:visitas}
\begin{tabular}{lr}
Día & Visitas\\
\hline
Lunes & 8\\
Martes & 12\\
Miércoles & 10\\
\end{tabular}
\end{table}
\section{Interpretación}
\[
\frac{8+12+10}{3}=10
\]
El promedio diario es de 10 visitas.
El documento se preparó según la documentación de \LaTeX{} \cite{latex}.
\begin{thebibliography}{9}
\bibitem{latex} The LaTeX Project. Core Documentation.
\texttt{latex-project.org/help/documentation/}
\end{thebibliography}
\end{document}
```

Desde la terminal, dentro de la carpeta de práctica, usa `latexmk -pdf informe.tex` (capítulo 11). `-pdf` selecciona la salida PDF. Si latexmk no está disponible pero sí pdfLaTeX, ejecuta `pdflatex informe.tex` dos veces para resolver las referencias y repite si el registro pide otra pasada. Busca total 30, promedio 10, tabla numerada y cita visible. LaTeX escribe la fórmula; no recalcula automáticamente los datos. Si cambias una cifra, verifica tú el resultado. Un signo de interrogación en la referencia indica que una clave o pasada falta; si hay un error de alineación, comprueba que cada fila tiene un solo `&`.

## ¿Cuándo usarlo?

Cuando necesites una entrega corta con resultados reproducibles y citas rastreables, no solo una tabla decorativa.

## Ensayo guiado: modifica y comprueba

Crea un informe sobre préstamos de material deportivo el jueves, viernes y sábado: 5, 7 y 12. Elige título, clave y fuente técnica adecuados. Explica el total y promedio y menciona que el indicador no identifica cuántas personas distintas acudieron. Después cambia el viernes a 10 y actualiza cálculo e interpretación; revisa que ninguna referencia quede sin resolver. Entrega el .tex, el PDF si compilas, y una nota con ambos resultados. Propón una gráfica y una diapositiva para explicar el promedio; no uses servicios de pago.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Informe breve

Mide visitas ficticias 3, 6, 9. Escribe tabla y expresión de promedio. Entrega cálculos y fuente con título.

### Intermedia · Revisión de valor

Mismo caso, cambia primera observación a 12 y añade referencia numerada a tabla y cita a documentación. Entrega ambos cálculos.

### Difícil · Auditoría de informe

Recibes datos 5,7,12 y un texto que declara promedio 12. Corrige dato derivado, explica que no mide personas distintas y diseña prueba de cambio 7→10.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Visitas 4,8,12: calcula promedio; cambia 12 a 3 y predice resultado. Define unidad correctamente. Explica por qué también hay que revisar el texto del informe.
- **7 días:** Informe de 3 tandas de visitas 2,6,10: crea tabla, promedio y una referencia ficticia para explicar el origen. Comprueba los mismos datos en los tres lugares.
- **30 días:** La tabla indica 4,8,12 pero el promedio está calculado con 4,8,9. Recalcula, señala qué cifra fue desactualizada y conserva la cita sin fingir una fuente real.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-14).

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: no se ejecutó el ejemplo en una distribución TeX.

[Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [latexmk (CTAN)](https://ctan.org/pkg/latexmk) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/).

[← Anterior](13-practica-facil-prepara-una-ficha.md)

**Siguiente:** [Siguiente · capítulo 15](15-practica-avanzada-entrega-reproducible-y-presentacion.md) cuando hayas terminado las prácticas.
