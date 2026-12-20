# 07 · Cita y comprueba tus referencias

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Imagina que alguien te pide encontrar la ficha que citaste. El número junto a tu frase le indica qué entrada buscar al final del documento. `\cite{registro}` pide una cita usando una clave interna; `\bibitem{registro}` asocia esa clave con la descripción escrita dentro de `thebibliography`. El 9 de `{9}` indica un ancho de referencia para la etiqueta, no cuántas obras debes incluir.

## ¿Por qué?

Si alguien lee tu informe necesita saber de dónde salió una idea y cómo encontrar la obra.

## ¿Para qué?

`\cite` usa una clave para enlazar con un elemento de `thebibliography`. La clave es una etiqueta interna, no el título que verá el lector.

## ¿Cómo?

![Llave en el texto → Entrada bibliográfica → Dos compilaciones](../assets/07-recorrido.svg)

Guarda `citas.tex` y compílalo dos veces con el entorno del capítulo 01. Las obras siguientes son ficticias para aprender el mecanismo; no las cites como fuentes en un trabajo real.

**Antes de probarlo:** Localiza las dos apariciones de registro antes de compilar. La primera pasada guarda información que la próxima usa para relacionar cita y fuente.

```latex
\documentclass{article}
\begin{document}
La ficha de ensayo se describe en \cite{registro}.
\begin{thebibliography}{9}
\bibitem{registro} Equipo de practica.
\emph{Registro de observaciones}. Material ficticio, 2026.
\end{thebibliography}
\end{document}
```

**Resultado esperado:** Una llamada [1] en el cuerpo y una entrada numerada [1] al final. Si ves `[?]`, confirma que coincidan las claves y vuelve a compilar.

## ¿Cuándo usarlo?

Este método sirve para documentos cortos con pocas fuentes. En uno grande, conviene un archivo `.bib` y un flujo bibliográfico coherente en lugar de mantener las entradas manualmente.

## Practica y comprueba

Añade una segunda obra ficticia con clave `guia` y cítala en otra oración.

Decide la clave de la segunda obra antes de escribirla y señala los dos lugares donde debe aparecer. Explica por qué puedes corregir el título de la obra sin cambiar su clave.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en LaTeX pendiente.

[Referencia técnica](https://www.latex-project.org/help/documentation/) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 7–8.

[← Anterior](06-escribe-formulas-que-se-puedan-leer.md) · [Siguiente →](08-reutiliza-formato-y-numera-fichas.md)
