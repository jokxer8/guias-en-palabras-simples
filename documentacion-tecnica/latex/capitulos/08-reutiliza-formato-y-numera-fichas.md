# 08 · Reutiliza formato y numera fichas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Imagina una bitácora de huerta: cada observación comienza con «Ficha» y un número. Si mañana cambias su aspecto, no quieres editar veinte líneas. Vas a pedirle a LaTeX que conserve el formato y lleve la cuenta.

## Recupera y prepara

Recuerda numeración automática de secciones. Identifica qué dato de una ficha cambia y qué se repite. Responde antes de consultar el ejemplo.

Una definición de comando se escribe una sola vez; cada llamada puede aportar contenido diferente. El orden de incremento y lectura determina numeración.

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

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

El PDF debe mostrar «Ficha 1: Sembramos tres tomates.» y «Ficha 2: Regamos al atardecer.». Si ves 0 en la primera, revisa si aumentaste el contador antes de leerlo. Cada llamada cuenta una ficha; escribir un párrafo normal no aumenta el contador.

</details>

## ¿Cuándo usarlo?

Cuando el mismo rótulo y formato se repiten en un informe. Para un texto de una sola línea, escribirlo directamente suele bastar.

## Ensayo guiado: modifica y comprueba

Inserta entre ambas fichas una observación tuya y decide cómo cambiar todas las etiquetas de «Ficha» a «Registro» con una sola edición. Predice la numeración antes de compilar.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Tres observaciones

Crea tres fichas de biblioteca con texto propio; entrega números y fuente que tenga una definición, tres llamadas.

### Intermedia · Cambio de etiqueta

Crea dos registros y cambia rótulo a Visita sin editar llamadas. Inserta otra visita al inicio; comprueba los tres números.

### Difícil · Numeración desplazada

Una plantilla muestra Registro 0, Registro 1; al añadir un párrafo normal cambia un contador cuando no debería. Diagnostica sin arreglar números a mano.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Tres fichas A,B,C usando contador. Inserta D antes de B y predice números; cambia etiqueta a Visita una sola vez. Explica qué elimina el contador del trabajo manual.
- **7 días:** Crea tres fichas con contador y formato compartido; agrega una antes de la segunda, predice numeración y explica una única modificación para el rótulo.
- **30 días:** El autor escribió números 1,2,3 a mano en cada ficha. Al insertar una queda repetido 2. Propón sustituir los números escritos por el contador y probar cuatro fichas.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-08).

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: el entorno de revisión no tiene las clases y paquetes necesarios.

[Referencia técnica](https://www.latex-project.org/help/documentation/source2e.pdf) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 9–10,13.

[← Anterior](07-cita-y-comprueba-referencias.md)

**Siguiente:** [Siguiente · capítulo 09](09-dibuja-una-grafica-con-tus-datos.md) cuando hayas terminado las prácticas.
