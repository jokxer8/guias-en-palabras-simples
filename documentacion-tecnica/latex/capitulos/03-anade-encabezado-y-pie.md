# 03 · Añade encabezado y pie

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](02-prepara-la-portada-de-tu-primer-informe.md) · [Siguiente tema: secciones y tipografía](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda portada y document. Dibuja dos páginas y predice qué texto se repite. Responde antes de consultar el ejemplo.

`\setlength{\headheight}{15pt}` fija espacio vertical del encabezado (pt es punto tipográfico). `\newpage` inicia otra página. Las posiciones se escriben entre corchetes.

## De qué trata este capítulo

Para que alguien encuentre una observación en tu informe de huerta, quieres que todas las páginas se identifiquen arriba y se numeren abajo. Un paquete añade herramientas: `\usepackage{fancyhdr}` las carga y `\pagestyle{fancy}` activa su estilo. `\fancyhead` escribe arriba, `\fancyfoot` abajo y `\thepage` da el número de la página actual. `[L]`, `[C]` y `[R]` indican izquierda, centro y derecha.

## ¿Por qué?
En un informe de varias páginas, el encabezado ayuda a reconocer el documento y el pie facilita indicar qué página hay que revisar.

## ¿Para qué?
Repetir el nombre del proyecto arriba y numerar las páginas automáticamente con `\thepage`.

## ¿Cómo?
![Escoge el estilo → Define posiciones → Compara dos páginas](../assets/03-recorrido.svg)

Si falta `fancyhdr.sty`, necesitas el paquete `fancyhdr` en tu distribución.

Guarda el código como `huerta-03.tex` en UTF-8. Si tienes pdfLaTeX, compílalo desde esa carpeta con `pdflatex -halt-on-error huerta-03.tex` y abre el PDF.

**Antes de probarlo:** Predice qué textos se repetirán y qué cifra cambiará. En el archivo, `\fancyhf{}` limpia los campos anteriores y `\newpage` fuerza otra página para que puedas comparar.

```latex
\documentclass{article}
\usepackage[T1]{fontenc}
\usepackage{fancyhdr}
\setlength{\headheight}{15pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{Huerta escolar}
\fancyhead[R]{Seguimiento}
\fancyfoot[C]{\thepage}
\begin{document}
\section{Semana 1}
Plantamos seis lechugas.
\newpage
\section{Semana 2}
Medimos su crecimiento.
\end{document}
```

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

Dos páginas con Huerta escolar a la izquierda y Seguimiento a la derecha del encabezado. El pie centrado muestra 1 y 2 respectivamente.

</details>

## ¿Cuándo usarlo?
Cuando debas revisar o citar páginas de un informe. Un estilo de página afecta encabezados y pies, no el formato interno de las secciones. La portada puede tener otro estilo.

### Ensayo guiado: modifica y comprueba
Conserva el nombre del proyecto a la izquierda, quita Seguimiento y mueve el número de página a la derecha. Comprueba que el número cambie de 1 a 2.

Dibuja el nuevo encabezado y el pie antes de programar. Decide qué instrucción borrar y qué letra cambiar para mover el número.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Informe de club

En dos páginas coloca Club de lectura arriba a la izquierda y número abajo al centro. Entrega boceto/fuente; números consecutivos.

### Intermedia · Bitácora de tres días

Con nombre Estación arriba a la derecha, tres páginas y número a la izquierda abajo. Añade una tercera página sin modificar números manualmente; entrega conteo.

### Difícil · Encabezados inconsistentes

Dos páginas de práctica muestran número 1 fijo y nombre repetido a ambos lados. Sin cambiar contenido, diagnostica si los campos se limpiaron y si el número es literal; entrega dos comprobaciones.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Dos páginas con Club arriba a la derecha y pie centro: bosqueja campos y número de cada una. Explica qué hace el contador en vez de escribir números fijos.
- **7 días:** Diseña dos páginas con encabezado izquierdo Taller, derecho Informe y pie centrado con número. Explica cómo comprobar cada región después de compilar.
- **30 días:** Una entrega tiene el número centrado en la primera página pero no en la segunda. Compara configuración de estilo y campos con los del modelo; distingue número de página de texto fijo.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-03).

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental; compilación de los ejemplos pendiente.

[fancyhdr: ficha y manual del autor](https://ctan.org/pkg/fancyhdr) · [Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: temario, capítulo 3](https://goalkicker.com/LaTeXBook/)

[04 · Organiza secciones y tipografía →](04-organiza-secciones-y-tipografia.md)

**Siguiente:** [Siguiente · capítulo 04](04-organiza-secciones-y-tipografia.md) cuando hayas terminado las prácticas.
