# 09 · Dibuja una gráfica con tus datos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En el capítulo 05 pusiste cifras en una tabla. Aquí usarás tres pares de datos para ver de un vistazo si cambiaron las plantas observadas durante la semana.

## Recupera y prepara

Recuerda tabla. Predice la posición de un punto con sus dos valores. Responde antes de consultar el ejemplo.

PGFPlots dibuja valores proporcionados, no los verifica por ti. Si el paquete falta, un fallo de entorno no equivale a una tendencia incorrecta.

## Las piezas antes de escribir

- `\usepackage{pgfplots}` carga el paquete de gráficas. `\pgfplotsset{compat=1.18}` elige un comportamiento de compatibilidad y requiere PGFPlots 1.18 o posterior. El signo `=` une el nombre de una opción con su valor.
- `\begin{tikzpicture}` y `\end{tikzpicture}` delimitan el dibujo. Dentro, `axis` es el entorno de los ejes. Sus opciones van entre corchetes: `xlabel` pone nombre al eje horizontal y `ylabel` al vertical. Las llaves conservan el texto completo de cada rótulo; la coma fuera de las llaves separa opciones.
- `\addplot coordinates` dibuja pares `(x,y)`: los paréntesis agrupan un punto y la coma separa su posición horizontal de su valor vertical. El punto y coma `;` termina esta orden de dibujo. No se imprime ninguno de esos signos.

## ¿Por qué?

La tabla da el valor exacto; una gráfica revela más rápido un aumento, una caída o una pausa.

## ¿Para qué?

Dibujar datos pequeños con ejes etiquetados y comprobar que la imagen representa los números originales.

## ¿Cómo?

![Prepara los pares → Dibuja en los ejes → Lee la tendencia](../assets/09-recorrido.svg)

Guarda el archivo como `plantas.tex` y compílalo como en el capítulo 01. Antes de hacerlo, lee `(2,5)` como «día 2, cinco plantas» y decide qué par debe verse más arriba.

```latex
\documentclass{article}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\begin{document}
\begin{tikzpicture}
\begin{axis}[xlabel={Día}, ylabel={Plantas observadas}]
\addplot coordinates {(1,3) (2,5) (3,4)};
\end{axis}
\end{tikzpicture}
\end{document}
```

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

El PDF debe tener tres puntos unidos: sube de 3 a 5 y baja a 4. El punto más alto es el día 2. Si falta `pgfplots.sty` o tu versión no admite el nivel indicado, no es un error en los datos: verifica qué versión trae tu distribución.

</details>

## ¿Cuándo usarlo?

Para comparar valores ordenados, como días o ensayos. Si solo importa leer valores exactos, conserva también una tabla.

## Ensayo guiado: modifica y comprueba

Elabora una gráfica de cuatro días que se mantenga igual en los dos primeros, suba el tercero y baje el cuarto, sin repetir el ejemplo. Dibújala a mano primero y nombra los dos ejes.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Tres días

Representa mediciones 1→2, 2→4, 3→4; rotula ejes Día y Visitas. Entrega pares y boceto; primer incremento y después tramo constante.

### Intermedia · Cuatro jornadas

Datos 5,3,3,6 por día. Prepara tabla, gráfica y explicación; si cambias día 4 a 2, actualiza ambos.

### Difícil · Ejes intercambiados

El gráfico de días 1,2,3 y visitas 8,4,7 usa (8,1),(4,2),(7,3). Identifica discordancia, corrige y comprueba los rótulos.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Días 1–3 visitas 6,2,5; escribe pares y predice los tramos sin invertir ejes. Explica qué representa cada eje y la unidad de los datos.
- **7 días:** Dos días hay 2 y 5 solicitudes y un tercero 5. Dibuja pares con día en eje horizontal, solicitudes en vertical, y señala tramo plano.
- **30 días:** Una gráfica pone día=(2,5,5) y solicitudes=(1,2,3). Diagnostica la inversión usando los datos originales, corrige etiquetas y pares sin alterar magnitudes.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-09).

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: el entorno de revisión no tiene las clases y paquetes necesarios.

[Referencia técnica](https://mirrors.ctan.org/graphics/pgf/contrib/pgfplots/doc/pgfplots.pdf) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 11.

[← Anterior](08-reutiliza-formato-y-numera-fichas.md)

**Siguiente:** [Siguiente · capítulo 10](10-crea-una-diapositiva-y-planea-un-poster.md) cuando hayas terminado las prácticas.
