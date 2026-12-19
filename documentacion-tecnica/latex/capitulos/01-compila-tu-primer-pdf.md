# 01 · Compila tu primer PDF

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Una nota sobre la lluvia ya dice lo que observaste; un PDF necesita distinguir título y párrafo. `\documentclass{article}` elige la presentación base; el bloque entre `\begin{document}` y `\end{document}` contiene lo que se imprime. En `\section{Observación}`, el comando crea un título y las llaves encierran su texto. El archivo `.tex` se escribe en el editor; `pdflatex` es el comando que se escribe en la terminal.

## ¿Por qué?

Cuando un informe crece, separar su contenido de su presentación evita corregir tamaños y estilos a mano en cada página.

## ¿Para qué?

Pasar de un archivo .tex a un PDF corto y comprobable.

## ¿Cómo?

![Texto .tex → compilador → PDF](../assets/01-recorrido.svg)

En una carpeta de prueba, guarda esto en UTF-8 como `lluvia.tex`. Con pdfLaTeX disponible, ejecuta `pdflatex -halt-on-error lluvia.tex` desde esa carpeta y abre `lluvia.pdf`. El entorno document marca lo que aparecerá en el PDF. La clase article define la presentación base; no es un lenguaje de programación de propósito general.

**Antes de probarlo:** Señala qué línea crea el título y cuál escribe la frase. Al compilar, comprueba que la barra y las llaves no se vean como parte del título.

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

Antes de editar, predice cuál de las dos líneas del PDF cambiará. Cambia solo la frase y comprueba que el título siga igual.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Revisión documental; el entorno de prueba no tiene los formatos de LaTeX necesarios para compilar.

[Referencia oficial](https://www.latex-project.org/help/documentation/) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Prepara la portada de tu primer informe](02-prepara-la-portada-de-tu-primer-informe.md).
