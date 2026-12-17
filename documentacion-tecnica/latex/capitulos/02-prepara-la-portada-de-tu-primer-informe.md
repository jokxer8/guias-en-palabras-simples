# 02 · Prepara la portada de tu primer informe

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](01-compila-tu-primer-pdf.md) · [Siguiente](03-anade-encabezado-y-pie.md)

## ¿Por qué?
Una portada permite identificar el informe sin buscar su número de versión o el nombre del equipo dentro del texto.

## ¿Para qué?
Definir título, autor y fecha por separado y reunirlos con `\maketitle`.

## ¿Cómo?
![Título, autor y fecha → Genera la portada → Empieza el resumen](../assets/02-recorrido.svg)

En `article`, `\maketitle` suele poner el título al inicio de la primera página, antes del resumen. Si necesitas una página exclusiva, cambia la primera línea a `\documentclass[titlepage]{article}`: la portada se separa del contenido. Edita solo la primera línea para comparar los dos diseños.

Guarda el código como `huerta-02.tex` en UTF-8. Si tienes pdfLaTeX, compílalo desde esa carpeta con `pdflatex -halt-on-error huerta-02.tex` y abre el PDF.

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\title{Informe de la huerta escolar}
\author{Equipo de ciencias}
\date{15 de diciembre de 2026}
\begin{document}
\maketitle
\section{Resumen}
Plantamos seis lechugas y registramos su crecimiento.
\end{document}
```

**Resultado esperado:** Con `article` sin opciones, el título, el equipo y la fecha aparecen antes del resumen. Con `[titlepage]`, la portada queda en una hoja propia y el resumen comienza en otra.

## ¿Cuándo usarlo?
Cuando entregues informes con datos de identificación. No uses `\today` si necesitas conservar la fecha de entrega al recompilar.

### Practica y comprueba
Pon «Huerta escolar: seguimiento de diciembre», «Grupo B» y una fecha fija. Activa `titlepage`. Comprueba dos páginas: portada y resumen.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** Revisión documental; compilación de los ejemplos pendiente.

[Clases estándar de LaTeX](https://ctan.org/pkg/classes) · [Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: temario, capítulo 2](https://goalkicker.com/LaTeXBook/)
