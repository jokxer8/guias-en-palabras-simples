# 01 · Compila tu primer PDF

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

En un editor de texto escribirás el contenido de un informe; LaTeX le da forma para producir un PDF. El archivo `.tex` guarda tus instrucciones. Por ejemplo, `\section{Observación}` indica que esa palabra debe aparecer como título de una sección. En la terminal, `pdflatex` lee el archivo y genera el PDF que puedes abrir y revisar.

## ¿Por qué?

Cuando un informe crece, separar su contenido de su presentación evita corregir tamaños y estilos a mano en cada página.

## ¿Para qué?

Pasar de un archivo .tex a un PDF corto y comprobable.

## ¿Cómo?

![Texto .tex → compilador → PDF](../assets/01-recorrido.svg)

En una carpeta de prueba, guarda esto en UTF-8 como `lluvia.tex`. Con pdfLaTeX disponible, ejecuta `pdflatex -halt-on-error lluvia.tex` desde esa carpeta y abre `lluvia.pdf`. El entorno document marca lo que aparecerá en el PDF. La clase article define la presentación base; no es un lenguaje de programación de propósito general.

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\begin{document}
\section{Observación}
La estación de prueba registró lluvia por la mañana.
\end{document}
```

**Resultado esperado:** El PDF contiene una sección Observación con su tilde y una frase. El archivo fuente sigue siendo texto editable.

## ¿Cuándo usarlo?

Para informes, artículos y documentos cuya estructura importa más que arrastrar elementos manualmente.

### Practica y comprueba

Cambia «por la mañana» por «por la tarde», recompila y vuelve a abrir el PDF. Si el visor no se actualiza, cierra y vuelve a abrir la copia del directorio correcto.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Revisión documental; el entorno de prueba no tiene los formatos de LaTeX necesarios para compilar.

[Referencia oficial](https://www.latex-project.org/help/documentation/) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Prepara la portada de tu primer informe](02-prepara-la-portada-de-tu-primer-informe.md).
