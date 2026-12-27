# 01 · Convierte una pregunta en pasos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-toma-decisiones-y-prueba-los-limites.md)

## De qué trata este capítulo

Imagina 11 cuadernos y fundas para 4. Puedes resolverlo con una cuenta, pero otra persona necesita saber qué recibe, qué hace y qué devuelve. Esa receta de pasos es un **algoritmo**. Hoy la escribirás como **pseudocódigo**: instrucciones en papel, no un programa para pegar en la terminal. La división entera dice cuántos grupos completos caben; el resto dice cuántos quedan fuera.

**Al terminar:** separar lo que ya sabes (entrada), lo que haces (pasos) y lo que entregas (salida). Basta papel y lápiz. Recuerda una cuenta de reparto: ¿si tienes 11 objetos, puedes formar tres grupos completos de cuatro? Justifica tu predicción antes de leer la comprobación.

## ¿Por qué?

Quieres saber cuántos paquetes completos puedes armar si cada uno lleva 4 cuadernos. Antes de elegir un lenguaje, necesitas decir qué haces con los cuadernos que sobran.

## ¿Para qué?

Una instrucción inequívoca permite que otra persona repita el reparto, verifique el resultado y detecte una interpretación incorrecta sin pedirte ayuda. No hace falta saber programar para expresar esa regla.

## ¿Cómo?

Lee ← como «guarda el resultado de la derecha con el nombre de la izquierda». ÷ indica división; «parte entera» conserva los grupos completos sin redondear hacia arriba; «resto» cuenta lo que queda fuera. Los paréntesis aclaran qué datos se aceptan. Un entero no negativo es 0 o un número total de objetos mayor que cero. × significa multiplicar y + sumar en la comprobación. El pseudocódigo se escribe con palabras y símbolos que representan pasos, no en una terminal.

~~~text
recibir total de cuadernos (un entero no negativo)
paquetes ← parte entera de total ÷ 4
sobrantes ← resto de total ÷ 4
mostrar paquetes y sobrantes
~~~

Ahora compara la predicción con el recorrido:

![11 cuadernos → Grupos de 4 → 2 paquetes; sobran 3](../assets/01-recorrido.svg)

Con 11 cuadernos haces 2 paquetes y sobran 3. La comprobación es 2 × 4 + 3 = 11. Con 0 obtienes 0 paquetes y 0 sobrantes. Cambia el total a 16 o a 3: haz la cuenta por tu cuenta antes de comprobarla. Una solución válida conserva todos los objetos: los paquetes completos multiplicados por su tamaño más los sobrantes dan el total inicial, y los sobrantes son menores que el tamaño del paquete.

Si te sale un paquete con 3 cuadernos, comprueba si redondeaste en vez de contar grupos completos. Si la suma no recupera el total inicial, revisa qué quedó fuera.

## ¿Cuándo usarlo?

Cuando alguien te explica una tarea de palabra y quieres dejar claro qué debe pasar en cada caso. Esta regla no admite cantidades negativas ni un tamaño de paquete cero; si aparecen esos datos, detente y revisa el problema, todavía no has aprendido a validar entradas mediante condiciones.

## Prácticas independientes

Resuelve en papel. Para cada reto, anota entrada, pasos, salida esperada y evidencia de que no se perdieron objetos. No mires la rectificación hasta formular tu propia solución.

| Nivel | Situación | Criterio de aceptación |
|---|---|---|
| Fácil | Una librería guarda 19 lápices en paquetes de 5. Necesita los paquetes completos y los sobrantes. | Ambos resultados, pasos claros y una comprobación que recupera los 19 lápices. |
| Intermedia | Un evento guarda 26 credenciales en sobres de 6. Elabora un procedimiento que funcione también para 0 credenciales o una cantidad menor al tamaño de sobre. | Misma regla para tres casos (26, 0 y 4); salida de paquetes y sobrantes correctas y explicación de cada límite. |
| Difícil | Una escuela tiene 17 fichas y puede usar fundas de 3 o de 4; quiere elegir la alternativa que deja menos fichas fuera de una funda completa. | Dos trazas completas, elección justificada a partir de los sobrantes y comprobación que conserva las 17 fichas. No se permite inventar otra capacidad. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

### Autoevaluación y repaso

¿Puedes identificar entrada, pasos y salida, explicar por qué no redondeaste y comprobar la cantidad inicial? Anota autonomía (sin ayuda / una pista / varias / solución / después de repetir).
- 24 horas: 9 objetos en grupos de 4: anota paquetes y sobrantes y conserva el total.
- 7 días: Reparte 23 fichas en grupos de 4 y 6, y justifica cuál deja menos fichas.
- 30 días: Un almacén declara 4 cajas completas de 6 para 23 piezas. Señala la incompatibilidad y calcula las cajas reales.

**Validación:** ejemplos de razonamiento revisados documentalmente; práctica pedagógica con estudiantes pendiente. [Diccionario de algoritmos del NIST](https://xlinux.nist.gov/dads/HTML/algorithm.html).

[Continúa al capítulo 02 →](02-toma-decisiones-y-prueba-los-limites.md)


**Recorrido de comprobación:** [Evaluación 01–04](../EVALUACION-ACUMULATIVA.md#tramo-01-04). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 02](02-toma-decisiones-y-prueba-los-limites.md).
