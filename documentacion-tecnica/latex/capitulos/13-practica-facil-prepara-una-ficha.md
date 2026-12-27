# 13 · Práctica fácil: prepara una ficha reproducible

Ya sabes convertir texto fuente en un PDF. Una biblioteca necesita una ficha de lectura corta que se pueda reconstruir y revisar. En esta primera práctica integral vas a combinar decisiones de formato, contenido y comprobación.

## Recupera y prepara

Recuerda secciones, tablas y citas. Explica cómo planificar una entrega breve. Responde antes de consultar el ejemplo.

En esta práctica de integración puedes consultar capítulos anteriores, no la rectificación antes de intentar. La tabla guía solo establece qué debe comprobarse.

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

## Ensayo guiado: modifica y comprueba

Resuelve estos retos sobre una ficha de préstamos nueva, sin copiar la ficha completa.

| Reto | Bloques que recupera | Evidencia |
|---|---|---|
| F1 | 01–04: documento, portada sencilla, encabezados, texto | Título «Ficha de préstamos» y dos secciones |
| F2 | 05–07: tablas, fórmulas, citas | Lunes 4, martes 1 y total correcto; cita a documentación oficial |
| F3 | 08–11: formato reutilizable, gráfica, presentación y entrega | Describe qué formato repetirías, bosqueja dos barras, una diapositiva y escribe un README con comando y PDF |
| F4 | 12: extensión musical | Decide si se necesita partitura, justifica sin instalarla |

Entrega el .tex y el PDF si puedes compilar, más tu README y bocetos. La gráfica y la diapositiva son bocetos en esta práctica fácil, no una compilación adicional.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Ficha de consulta

Biblioteca ficticia: miércoles 2 y jueves 6 préstamos. Crea ficha con título, secciones y tabla. Entrega fuente, cálculo e índice simple si procede.

### Intermedia · Ficha informativa

Para esos datos añade una referencia real de documentación técnica y bosquejo de gráfica. Explica por qué no requiere notación musical.

### Difícil · Entrega a una compañera

Cambia jueves a 7 en una copia, actualiza cálculo y gráfica; crea README con comando y prueba. Entrega evidencia de original intacto.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Ficha lunes 5 y martes 2 préstamos: bosqueja tabla y total; cambia lunes a 6 en copia y predice cambio. Explica cómo la unidad permite leer el total.
- **7 días:** Ficha ficticia con tareas A=3 minutos y B=5 minutos. Organiza dos filas de una tabla, total y portada simple; distingue columna de unidad.
- **30 días:** Una ficha mezcla minutos y horas en una sola suma. Con A=3 minutos y B=5 horas, explica qué debe etiquetarse o distinguirse antes de calcular; no cambies valores de origen.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-13).

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: no se ejecutó el ejemplo en una distribución TeX.

[Referencia técnica](https://www.latex-project.org/help/documentation/) · [Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/).

[← Anterior](12-explora-la-notacion-musical.md)

**Siguiente:** [Siguiente · capítulo 14](14-practica-intermedia-informe-con-tabla-formula-y-citas.md) cuando hayas terminado las prácticas.
