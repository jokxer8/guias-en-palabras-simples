# 10 · Crea una diapositiva y planea un póster

Presentarás el resultado de una feria escolar. Una diapositiva acompaña lo que dices; un póster debe entenderse sin que estés al lado.

## Recupera y prepara

Recuerda article y clases. Explica por qué un informe y una lámina tienen finalidades distintas. Responde antes de consultar el ejemplo.

Beamer es una clase de documento. Un frame representa una diapositiva en este ejemplo sin superposiciones. Un póster requiere su propio formato; el bosquejo no equivale a PDF.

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

## Ensayo guiado: modifica y comprueba

Crea una diapositiva de una campaña de lectura y bosqueja el mismo resultado como póster que se entienda sin narrador. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Una lámina

Una jornada recibió seis equipos. Diseña título Comprueba participación y una frase. Entrega fuente y boceto de una lámina.

### Intermedia · Dos públicos

Presenta resultado 12 libros prestados en dos frames: contexto y resultado. Bosqueja póster independiente con título, dato, evidencia.

### Difícil · Lámina ilegible

Un frame combina 6 frases y el título no indica hallazgo. Reestructura en dos frames y comprueba que el dato «8 equipos» no cambie.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Para 4 equipos y 9 estudiantes diseña dos frames; uno contexto y uno resultado. No mezcles cifras. Explica por qué una lámina resume y no sustituye el informe.
- **7 días:** Diseña presentación de dos frames para contar 3 salas y 12 asistentes: contexto y resultado; asigna una idea principal a cada frame y registra cuándo sería útil un póster.
- **30 días:** Una lámina repite texto largo del informe y omite unidad del 12. Rediseña una versión breve que conserve asistentes y salas claramente etiquetados.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-10).

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: no se ejecutaron los ejemplos en una distribución LaTeX.

[Referencia técnica](https://ctan.org/pkg/beamer) · [Referencia complementaria](https://ctan.org/pkg/beamerposter) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 12, 16.

[← Anterior](09-dibuja-una-grafica-con-tus-datos.md)

**Siguiente:** [Siguiente · capítulo 11](11-compila-y-documenta-una-herramienta.md) cuando hayas terminado las prácticas.
