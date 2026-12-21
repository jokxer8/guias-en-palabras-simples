# 10 · Crea una diapositiva y planea un póster

Presentarás el resultado de una feria escolar. Una diapositiva acompaña lo que dices; un póster debe entenderse sin que estés al lado.

## Antes de empezar

En el editor guarda un archivo con extensión `.tex`. `\documentclass{beamer}` elige la clase que regula diapositivas. La barra `\` inicia un comando y las llaves `{}` encierran su argumento. `\begin` y `\end` abren y cierran ambientes con el mismo nombre. `document` encierra el contenido que aparecerá en el PDF y `frame` encierra una diapositiva. `\frametitle` define el título de esa diapositiva; el texto normal de abajo aparece como su contenido.

![Escribe el mensaje → Prepara una lámina → Comprueba el PDF](../assets/10-recorrido.svg)

## ¿Por qué?

Separar el mensaje del diseño y escoger un formato según cómo lo verá el público.

## ¿Para qué?

Para crear un material visual corto y decidir qué información debe quedar visible sin explicación oral.

## ¿Cómo?

Primero elige la clase, luego agrega un `frame` dentro de `document`; por último escribe un título que explique el dato. Antes de compilar, predice cuántas páginas tendrá el PDF.

```latex
\documentclass{beamer}
\begin{document}
\begin{frame}
\frametitle{Feria escolar}
Participaron ocho equipos.
\end{frame}
\end{document}
```

Busca una página titulada «Feria escolar». Si falta `beamer.cls`, tu instalación no tiene la clase. Para un póster, elige primero el formato que solicita el evento y distribuye título, hallazgo y evidencia en bloques; `beamerposter` extiende Beamer para tamaños grandes.

## ¿Cuándo usarlo?

Cuando la audiencia necesita seguir una exposición o consultar las conclusiones en un espacio de exhibición.

## Practica y comprueba

Crea una diapositiva de una campaña de lectura y bosqueja el mismo resultado como póster que se entienda sin narrador. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: no se ejecutaron los ejemplos en una distribución LaTeX.

[Referencia técnica](https://ctan.org/pkg/beamer) · [Referencia complementaria](https://ctan.org/pkg/beamerposter) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 12, 16.

[← Anterior](09-dibuja-una-grafica-con-tus-datos.md) · [Siguiente →](11-compila-y-documenta-una-herramienta.md)
