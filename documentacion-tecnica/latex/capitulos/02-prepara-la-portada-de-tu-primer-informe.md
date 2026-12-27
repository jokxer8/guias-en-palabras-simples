# 02 · Prepara la portada de tu primer informe

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](01-compila-tu-primer-pdf.md) · [Siguiente](03-anade-encabezado-y-pie.md)

## Recupera y prepara

Recuerda clase, contenido y el archivo de salida; explica qué información se verá al principio. Responde antes de consultar el ejemplo.

La parte anterior a `\begin{document}` prepara el documento. En `\date{...}` una fecha literal no cambia cuando recompilas. `[titlepage]` es una opción de clase.

## De qué trata este capítulo

Tu informe necesita un nombre para que no se confunda con el de otro grupo. `\title`, `\author` y `\date` preparan por separado el título, el autor y la fecha. Las llaves contienen el dato de cada instrucción. `\maketitle` reúne y muestra esos datos, por eso se ejecuta dentro de `document`. La opción `[titlepage]` cambia el lugar de la portada sin cambiar su contenido.

## ¿Por qué?
Una portada permite identificar el informe sin buscar su número de versión o el nombre del equipo dentro del texto.

## ¿Para qué?
Definir título, autor y fecha por separado y reunirlos con `\maketitle`.

## ¿Cómo?
![Título, autor y fecha → Genera la portada → Empieza el resumen](../assets/02-recorrido.svg)

En `article`, `\maketitle` suele poner el título al inicio de la primera página, antes del resumen. Si necesitas una página exclusiva, cambia la primera línea a `\documentclass[titlepage]{article}`: la portada se separa del contenido. Edita solo la primera línea para comparar los dos diseños.

Guarda el código como `huerta-02.tex` en UTF-8. Si tienes pdfLaTeX, compílalo desde esa carpeta con `pdflatex -halt-on-error huerta-02.tex` y abre el PDF.

**Antes de probarlo:** Separa las líneas que definen los datos de la que los hace visibles. Si cambias solo el equipo, decide qué única línea debes tocar.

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

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

Con `article` sin opciones, el título, el equipo y la fecha aparecen antes del resumen. Con `[titlepage]`, la portada queda en una hoja propia y el resumen comienza en otra.

</details>

## ¿Cuándo usarlo?
Cuando entregues informes con datos de identificación. No uses `\today` si necesitas conservar la fecha de entrega al recompilar.

### Ensayo guiado: modifica y comprueba
Pon «Huerta escolar: seguimiento de diciembre», «Grupo B» y una fecha fija. Activa `titlepage`. Comprueba dos páginas: portada y resumen.

Dibuja antes dónde quedará el resumen con y sin titlepage; luego compila cada versión y explica por qué no tuviste que duplicar el título.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Portada de taller

Prepara portada de un taller de lectura: título, Equipo A, fecha 3 de marzo de 2027. Entrega fuente; la fecha debe permanecer fija.

### Intermedia · Dos diseños

Con el mismo contenido de una feria, compara article normal y titlepage. Inserta una sección Contexto. Entrega esquema/página de cada variante; no dupliques título.

### Difícil · Portada vacía

Una ficha define tres metadatos pero el PDF solo muestra Resumen. Otra fuente muestra la fecha actual cuando debiera conservar 7 de julio. Diagnostica por separado; entrega correcciones y prueba.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Título Jornada, autor Grupo B, fecha 5 mayo 2027. Indica dónde declarar cada dato y qué comando los imprime. Explica por qué declarar título y mostrarlo son acciones distintas.
- **7 días:** Arma una portada ficticia de informe «Inventario», autora Ana y fecha explícita 10 de junio; coloca dos frases del cuerpo tras la portada. Distingue declaración y acción que muestra.
- **30 días:** Un documento cambia el título en metadatos pero no muestra portada. Localiza el comando que aplica los metadatos dentro del documento y explica qué no hace title por sí solo.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-02).

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental; compilación de los ejemplos pendiente.

[Clases estándar de LaTeX](https://ctan.org/pkg/classes) · [Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [GoalKicker: temario, capítulo 2](https://goalkicker.com/LaTeXBook/)

**Siguiente:** [Siguiente · capítulo 03](03-anade-encabezado-y-pie.md) cuando hayas terminado las prácticas.
