# 04 · Organiza secciones y tipografía

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](03-anade-encabezado-y-pie.md) · [Siguiente](05-presenta-datos-en-tablas.md)

## Recupera y prepara

Recuerda sección y encabezado. Explica qué diferencia hay entre estructura del texto y decoración. Responde antes de consultar el ejemplo.

El asterisco de `\section*{...}` pide la versión sin numeración. `\tableofcontents` usa los datos auxiliares de una compilación anterior; la segunda actualiza el índice.

## De qué trata este capítulo

La siembra y el riego son partes de un mismo tema; los agradecimientos no son otro resultado. `\section` crea un título principal, `\subsection` crea uno dentro de ese título y `\section*` crea un título sin número que no entra automáticamente en el índice. `\tableofcontents` coloca el índice. `\textbf` y `\emph` solo destacan palabras dentro de un párrafo.

## ¿Por qué?

Si todos los títulos se parecen al resto del texto, cuesta encontrar un resultado en un informe de varias páginas.

## ¿Para qué?

Distinguir la jerarquía del documento (`\section`, `\subsection`) del énfasis dentro de una frase (`\textbf`, `\emph`).

## ¿Cómo?

![Ordena el contenido → Marca la jerarquía → Compila y compara](../assets/04-recorrido.svg)

No escribas manualmente los números: la clase `article` organiza la numeración. Guarda el ejemplo como `huerta-04.tex` en UTF-8 y compílalo dos veces con `pdflatex -halt-on-error huerta-04.tex`: la segunda pasada incorpora el índice que la primera escribió.

**Antes de probarlo:** Haz un esquema del índice en papel: debajo de «Huerta escolar» deben quedar «Siembra» y «Riego». La primera compilación guarda los datos del índice y la siguiente los usa.

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\begin{document}
\tableofcontents
\section{Huerta escolar}
\subsection{Siembra}
Plantamos \textbf{seis lechugas} en dos bandejas.
\subsection{Riego}
Anotamos el riego al \emph{final de cada día}.
\section*{Agradecimientos}
Gracias al equipo de aula.
\end{document}
```

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

El PDF muestra `1 Huerta escolar`, `1.1 Siembra` y `1.2 Riego` en el índice y en el cuerpo; «Agradecimientos» no se numera ni aparece en el índice. «seis lechugas» se ve en negrita y el énfasis aparece en cursiva en este párrafo.

</details>

## ¿Cuándo usarlo?

Al ampliar un informe, manual o trabajo universitario; emplea `\emph` para expresar importancia y reserva la negrita para indicar un dato que se debe localizar rápidamente.

### Ensayo guiado: modifica y comprueba

Añade una sección principal `Resultados`, una subsección `Medición` debajo y una nota final sin numeración. Compila dos veces y compara cuerpo e índice.

Decide qué partes nuevas deben figurar en el índice y justifica por qué la nota final no va ahí. Compara la numeración del PDF con tu esquema.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Manual de actividad

Crea secciones Preparación y Registro; debajo de Registro coloca Materiales. Entrega el árbol e índice previsto; no numeres manualmente.

### Intermedia · Nota de agradecimiento

Añade nota final no numerada a un informe y destaca solamente fecha con negrita y una palabra con énfasis. Entrega fuente y comprobación visual.

### Difícil · Índice anterior

Una sección agregada existe en el cuerpo, pero no aparece en el índice del PDF. Otra sección con estrella falta siempre. Distingue causas y registra prueba sin escribir TOC manual.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Dibuja árbol Registro, debajo Día, y una Nota final estrellada. Predice qué incluirá índice. Explica la función de la estrella en esa estructura.
- **7 días:** Diseña un documento con sección Inventario, subsección Herramientas y sección final sin número. Bosqueja jerarquía y entradas del índice.
- **30 días:** El índice muestra Apartado A pero no Nota final. Decide si la omisión proviene de una sección con estrella o de no recompilar; explica qué revisar antes de cambiar el contenido.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-04).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../EVALUACIONES-ACUMULATIVAS.md#recuperacion-1) desde esa fecha. No empiezan al leer una lección previa.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: `pdflatex` está presente en el entorno de revisión, pero no se encontró la clase `article` ni un formato utilizable.

[Documentación del Proyecto LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: capítulo 4](https://goalkicker.com/LaTeXBook/)

## Antes de continuar: evaluación del módulo 1

Acabas de practicar Section, subsection, estrella e índice. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../EVALUACIONES-ACUMULATIVAS.md#modulo-1) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](04-organiza-secciones-y-tipografia.md) y repite la [recuperación del módulo](../EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).

**Siguiente:** [Siguiente · capítulo 05](05-presenta-datos-en-tablas.md) cuando hayas terminado las prácticas.
