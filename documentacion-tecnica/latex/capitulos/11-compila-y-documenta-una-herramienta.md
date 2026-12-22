# 11 · Compila y documenta una herramienta

Vas a explicar una plantilla de diplomas a alguien que no la creó. Si das el archivo sin indicar cómo construir su PDF, esa persona tendrá que adivinarlo.

## Antes de empezar

Abre una terminal en la carpeta que contiene `diploma.tex`. `latexmk` es el programa que coordina las pasadas de compilación; `-pdf` pide que produzca un PDF con pdfLaTeX y `diploma.tex` es el archivo de entrada. El guion introduce la opción y los espacios separan las tres piezas. Guarda aparte un README, un archivo de texto que diga qué hace la plantilla, qué necesita y cómo comprobar la salida.

![Identifica el .tex → Compila la entrada → Revisa la salida](../assets/11-recorrido.svg)

## ¿Por qué?

Dar a otra persona una forma repetible de construir y revisar el PDF.

## ¿Para qué?

Para que el PDF no dependa de recordar pasos que solo conoce quien creó la plantilla.

## ¿Cómo?

En LaTeX, el comando `\'` pone tilde en la letra que sigue. En el editor escribe este diploma de una página. Como antes, las llaves encierran valores y `document` delimita el contenido; esta vez `article` selecciona un documento normal, no una presentación.

```latex
\documentclass{article}
\begin{document}
Diploma de participaci\'on.
\end{document}
```

Guarda el archivo y ejecuta esta orden en la terminal. Antes de abrir el resultado, anota su nombre esperado.

```bash
latexmk -pdf diploma.tex
```

Debe generarse `diploma.pdf`. Si el programa no se reconoce, no está disponible en tu terminal; si el compilador señala un problema del archivo, lee el primer error antes de cambiar varios comandos. Una plantilla es distinta de un paquete: si más tarde creas un paquete, documenta también sus opciones y ejemplos; el sistema `doc` permite presentar documentación y código de LaTeX juntos.

## ¿Cuándo usarlo?

Al compartir una plantilla o preparar una entrega que otra persona deba reproducir.

## Practica y comprueba

Prepara las instrucciones para que otra persona compile una ficha de asistencia de una página a partir de `asistencia.tex`. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: no se ejecutaron los ejemplos en una distribución LaTeX.

[Referencia técnica](https://ctan.org/pkg/latexmk) · [Referencia complementaria](https://ctan.org/pkg/doc) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 14–15.

[← Anterior](10-crea-una-diapositiva-y-planea-un-poster.md) · [Siguiente →](12-explora-la-notacion-musical.md)
