# 11 · Compila y documenta una herramienta

Vas a explicar una plantilla de diplomas a alguien que no la creó. Si das el archivo sin indicar cómo construir su PDF, esa persona tendrá que adivinarlo.

## Recupera y prepara

Recuerda primera compilación y segunda pasada. Identifica qué archivo fuente necesita un lector. Responde antes de consultar el ejemplo.

`latexmk -pdf` coordina las pasadas; una salida PDF existente puede pertenecer a una compilación anterior. Lee el registro de fallos y confirma fecha/ruta.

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

## Ensayo guiado: modifica y comprueba

Prepara las instrucciones para que otra persona compile una ficha de asistencia de una página a partir de `asistencia.tex`. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Entrega de ficha

Redacta README para compilar carnet.tex. Indica requisito, orden y salida esperada. Entrega texto y verifica contenido, no solo existencia.

### Intermedia · Reconstrucción limpia

Prepara ficha de un club y copia únicamente fuentes y README a carpeta vacía. Contrasta si puedes repetir. Entrega inventario y prueba, no hashes obligatorios.

### Difícil · Salida antigua

Un compañero ve diploma.pdf, pero el último registro muestra error. Otra copia carece de latexmk. Clasifica ambas y define plan de comprobación.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Diseña README para cartel.tex con requisito, orden y salida; si log señala error pero PDF existe, explica qué queda pendiente. Explica por qué abrir un PDF no prueba la compilación más reciente.
- **7 días:** Paquete ficticio nota.tex y README: lista entrada, herramienta, comando de compilación, salida y cómo reconocer error; bosqueja revisión de log antes de distribuir.
- **30 días:** El PDF abre, pero corresponde a una versión anterior y el último log tiene error. Diseña prueba de entrega reproducible que separa existencia del archivo de compilación exitosa.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-11).

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: no se ejecutaron los ejemplos en una distribución LaTeX.

[Referencia técnica](https://ctan.org/pkg/latexmk) · [Referencia complementaria](https://ctan.org/pkg/doc) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 14–15.

[← Anterior](10-crea-una-diapositiva-y-planea-un-poster.md)

**Siguiente:** [Siguiente · capítulo 12](12-explora-la-notacion-musical.md) cuando hayas terminado las prácticas.
