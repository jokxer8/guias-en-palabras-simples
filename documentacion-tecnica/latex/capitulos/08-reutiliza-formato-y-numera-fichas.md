# 08 · Reutiliza formato y numera fichas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Imagina una bitácora de huerta: cada observación comienza con «Ficha» y un número. Si mañana cambias su aspecto, no quieres editar veinte líneas. Vas a pedirle a LaTeX que conserve el formato y lleve la cuenta.

## Las piezas antes de escribir

- `\documentclass[11pt]{article}` elige la clase `article` y solicita 11 puntos como tamaño base. Los corchetes encierran una opción; las llaves contienen el nombre de la clase.
- `\newcounter{ficha}` crea un contador llamado `ficha` e inicia en cero. `\stepcounter{ficha}` suma uno y `\arabic{ficha}` muestra su valor con cifras como 1, 2 y 3.
- `\newcommand{\ficha}[1]{...}` crea una instrucción reutilizable llamada `\ficha`. `[1]` indica que recibe un dato; `#1` es el lugar donde se coloca ese dato. Las llaves exteriores guardan todo el cuerpo de la instrucción. Los puntos en esta explicación no se escriben en el archivo.
- Dentro del cuerpo, `\par` termina el párrafo y `\textbf{...}` pone en negrita lo que encierran sus llaves, como en el capítulo 04. Los dos puntos son texto; `\ ` (barra seguida de un espacio) pide un espacio visible después de ellos.
- Como en el capítulo 01, `\begin{document}` abre el contenido y `\end{document}` lo cierra. Escribe el código en el editor y compila `fichas.tex` con el mismo motor de ese capítulo.

## ¿Por qué?

La numeración escrita a mano queda desordenada cuando insertas una ficha entre otras dos.

## ¿Para qué?

Separar tres decisiones: qué tipo de documento produces, qué formato repites y cuándo avanza la numeración.

## ¿Cómo?

![Define el estilo → Avanza el contador → Escribe la ficha](../assets/08-recorrido.svg)

Predice qué pasaría si la orden que suma uno apareciera al final de la ficha en vez de al principio. Luego separa en el ejemplo las definiciones (antes del contenido) de las dos llamadas que escriben fichas.

```latex
\documentclass[11pt]{article}
\newcounter{ficha}
\newcommand{\ficha}[1]{\stepcounter{ficha}\par\textbf{Ficha \arabic{ficha}:}\ #1\par}
\begin{document}
\ficha{Sembramos tres tomates.}
\ficha{Regamos al atardecer.}
\end{document}
```

**Resultado esperado:** El PDF debe mostrar «Ficha 1: Sembramos tres tomates.» y «Ficha 2: Regamos al atardecer.». Si ves 0 en la primera, revisa si aumentaste el contador antes de leerlo. Cada llamada cuenta una ficha; escribir un párrafo normal no aumenta el contador.

## ¿Cuándo usarlo?

Cuando el mismo rótulo y formato se repiten en un informe. Para un texto de una sola línea, escribirlo directamente suele bastar.

## Practica y comprueba

Inserta entre ambas fichas una observación tuya y decide cómo cambiar todas las etiquetas de «Ficha» a «Registro» con una sola edición. Predice la numeración antes de compilar.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Compilación pendiente: el entorno de revisión no tiene las clases y paquetes necesarios.

[Referencia técnica](https://www.latex-project.org/help/documentation/source2e.pdf) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 9–10,13.

[← Anterior](07-cita-y-comprueba-referencias.md) · [Siguiente →](09-dibuja-una-grafica-con-tus-datos.md)
