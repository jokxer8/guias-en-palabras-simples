# 09 · Dibuja una gráfica con tus datos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En el capítulo 05 pusiste cifras en una tabla. Aquí usarás tres pares de datos para ver de un vistazo si cambiaron las plantas observadas durante la semana.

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

**Resultado esperado:** El PDF debe tener tres puntos unidos: sube de 3 a 5 y baja a 4. El punto más alto es el día 2. Si falta `pgfplots.sty` o tu versión no admite el nivel indicado, no es un error en los datos: verifica qué versión trae tu distribución.

## ¿Cuándo usarlo?

Para comparar valores ordenados, como días o ensayos. Si solo importa leer valores exactos, conserva también una tabla.

## Practica y comprueba

Elabora una gráfica de cuatro días que se mantenga igual en los dos primeros, suba el tercero y baje el cuarto, sin repetir el ejemplo. Dibújala a mano primero y nombra los dos ejes.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: el entorno de revisión no tiene las clases y paquetes necesarios.

[Referencia técnica](https://mirrors.ctan.org/graphics/pgf/contrib/pgfplots/doc/pgfplots.pdf) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 11.

[← Anterior](08-reutiliza-formato-y-numera-fichas.md) · [Siguiente →](10-crea-una-diapositiva-y-planea-un-poster.md)
