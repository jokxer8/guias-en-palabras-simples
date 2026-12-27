# 01 · Compila tu primer PDF

[Preparación inicial: lectura o laboratorio](../PREPARA-TU-ENTORNO.md)

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Observa y prepara

Imagina una nota de texto y su versión impresa. Qué parte usarías como título y cuál como párrafo? No necesitas saber todavía qué es .tex; lo aprenderás aquí.

Un documento tiene instrucciones y contenido. La barra invertida inicia un comando. `\usepackage[T1]{fontenc}` selecciona codificación de fuente: los corchetes contienen la opción, las llaves el nombre del paquete. Guarda como texto UTF-8. `-halt-on-error` detiene la compilación ante un error. Comprueba primero `pdflatex --version` y `kpsewhich article.cls`; si faltan, no instales nada para esta práctica.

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

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

El PDF contiene una sección Observación con su tilde y una frase. El archivo fuente sigue siendo texto editable.

</details>

## ¿Cuándo usarlo?

Para informes, artículos y documentos cuya estructura importa más que arrastrar elementos manualmente.

### Ensayo guiado: modifica y comprueba

Cambia «por la mañana» por «por la tarde», recompila y vuelve a abrir el PDF. Si el visor no se actualiza, cierra y vuelve a abrir la copia del directorio correcto.

Antes de editar, predice cuál de las dos líneas del PDF cambiará. Cambia solo la frase y comprueba que el título siga igual.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Aviso de biblioteca

Crea aviso.tex con sección Horario y una frase «Abre a las nueve». Entrega fuente y, si hay motor, PDF; título y frase aparecen sin barras ni llaves.

### Intermedia · Ficha de aula

En una carpeta distinta, crea ficha.tex con sección Materiales y la frase «Lápices útiles»; cambia después solo el título a Recursos. Presenta dos resultados o bocetos anotados.

### Difícil · Documento que no se puede abrir

Trabaja en dos carpetas nuevas ficticias. Caso A, nota.tex tiene exactamente estas líneas, y no existe ningún PDF reciente:

~~~text
\documentclass{article}
\usepackage[T1]{fontenc}
\begin{document}
\section{Horario}
Abre a las nueve.
~~~

Caso B: en la carpeta nueva hay una fuente completa igual al ejemplo Fácil, con sección Horario; en otra carpeta quedó un PDF antiguo llamado aviso.pdf cuyo título es Materiales. No se afirma que el visor esté abierto sobre la copia correcta. Clasifica A y B, repara solo A en una copia, y explica cómo comprobar ruta y título en B. Si falta el motor, entrega fuente y un plan de comprobación, no un PDF inventado.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Bosqueja fuente con sección Aula y frase «Está abierta»; predice qué texto se imprime y qué llaves no. Explica qué diferencia hay entre fuente y PDF.
- **7 días:** Escribe un archivo .tex mínimo con clase article, documento y dos frases dentro; señala qué parte es instrucción y qué parte verá el lector.
- **30 días:** Se conserva un PDF antiguo tras editar la fuente y la compilación informa error de llave. ¿Qué archivos y log comparas para no confundir el PDF previo con el nuevo?
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-01).

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental; el entorno de prueba no tiene los formatos de LaTeX necesarios para compilar.

[Referencia oficial](https://www.latex-project.org/help/documentation/) · [Ver qué sigue](../PLAN-MAESTRO.md)


**Siguiente:** [Siguiente · capítulo 02](02-prepara-la-portada-de-tu-primer-informe.md) cuando hayas terminado las prácticas.
