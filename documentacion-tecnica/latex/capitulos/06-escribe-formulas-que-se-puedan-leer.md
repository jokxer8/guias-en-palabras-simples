# 06 · Escribe fórmulas que se puedan leer

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda tabla y datos. Explica qué diferencia hay entre un cálculo y escribir su expresión. Responde antes de consultar el ejemplo.

`\overline{x}` dibuja una barra sobre x; no calcula el promedio. `x_1` y `a^{2}` colocan índices dentro del modo matemático.

## De qué trata este capítulo

El promedio de 4 y 6 es 5. En un informe quieres que el lector vea, sin adivinar, que toda la suma se divide entre 2. `\( ... \)` deja la expresión en la frase y `\[ ... \]` la lleva a su propio renglón. En `\frac{4+6}{2}`, el primer grupo de llaves contiene el numerador y el segundo el denominador. `_` baja un subíndice y `^` levanta un exponente.

## ¿Por qué?

Cuando una fracción se escribe en texto corrido no siempre queda claro dónde termina el numerador.

## ¿Para qué?

Usa modo matemático en línea para expresiones cortas y un bloque centrado para relaciones que merecen su propio renglón.

## ¿Cómo?

![Expresión en texto → Agrupa con llaves → Comprueba el PDF](../assets/06-recorrido.svg)

Guarda el archivo como `formula.tex` en tu carpeta de práctica. Compílalo con el mismo editor y motor del capítulo 01. El paquete `amsmath` debe estar en tu distribución.

**Antes de probarlo:** Ubica el 4 y el 6 en el mismo grupo antes de compilar. La barra sobre la x, escrita con `\overline{x}`, identifica el promedio en este ejemplo.

```latex
\documentclass{article}
\usepackage{amsmath}
\begin{document}
El primer dato es \(x_1=4\).
\[
  \overline{x} = \frac{x_1+x_2}{2}
               = \frac{4+6}{2} = 5 .
\]
Un cuadrado se escribe \(a^{2}\).
\end{document}
```

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

Un PDF con x₁ en línea, una fracción con numerador 4 + 6 y denominador 2, y a² en línea.

</details>

## ¿Cuándo usarlo?

Cuando la notación debe verse igual en todo el documento. No uses el modo matemático para un párrafo; reserva las fórmulas para las expresiones.

## Ensayo guiado: modifica y comprueba

Agrega un tercer dato `x_3=8` y muestra el promedio correcto.

Con un tercer dato, calcula primero el resultado a mano y explica por qué cambia también el denominador. Comprueba que el PDF muestre el grupo completo.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Fracción del taller

Representa 3+9 dividido por 2 como fracción en bloque y un subíndice en texto. Entrega fuente y calcula antes.

### Intermedia · Tres observaciones

Datos 2, 7 y 9. Presenta promedio como fracción y área a² dentro de una frase. Entrega fuente y cálculo coherente.

### Difícil · Fórmula desactualizada

Una ficha cambia un dato de 6 a 10 pero conserva denominador 2 y resultado 5 de 4,6. Determina qué valores cambian y por qué; prueba también una tercera observación 7.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Representa promedio de 4 y 8 como fracción; cambia 8 a 10 y recalcula. Explica qué representan numerador y denominador.
- **7 días:** Dos grupos de cantidades 2,6 y 5,9. Redacta dos fracciones promedio, identifica numerador y denominador, calcula resultados y unidades.
- **30 días:** La fórmula del promedio usa suma de dos valores sin dividir. Con 4 y 8 contrasta la salida incorrecta con la definición y corrige el denominador.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-06).

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en LaTeX pendiente.

[Referencia técnica](https://www.latex-project.org/help/documentation/) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 6.

[← Anterior](05-presenta-datos-en-tablas.md)

**Siguiente:** [Siguiente · capítulo 07](07-cita-y-comprueba-referencias.md) cuando hayas terminado las prácticas.
