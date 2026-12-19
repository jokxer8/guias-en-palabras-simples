# 01 · Convierte una pregunta en pasos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-toma-decisiones-y-prueba-los-limites.md)

## De qué trata este capítulo

Imagina 11 cuadernos y fundas para 4. Puedes resolverlo con una cuenta, pero otra persona necesita saber qué recibe, qué hace y qué devuelve. Esa receta de pasos es un **algoritmo**. Hoy la escribirás como **pseudocódigo**: instrucciones en papel, no un programa para pegar en la terminal. La división entera dice cuántos grupos completos caben; el resto dice cuántos quedan fuera.

**Al terminar:** Separar lo que ya sabes (entrada), lo que haces (pasos) y lo que entregas (salida).

![11 cuadernos → Grupos de 4 → 2 paquetes; sobran 3](../assets/01-recorrido.svg)

Lee `←` como «guarda el resultado de la derecha con el nombre de la izquierda». Antes de seguir las instrucciones, imagina dos paquetes de 4: cubren 8 cuadernos. Los otros 3 son el **resto**; no cuentan como un tercer paquete. Esa diferencia es la que el algoritmo debe comunicar.

## ¿Por qué?
Quieres saber cuántos paquetes completos puedes armar si cada uno lleva 4 cuadernos. Antes de elegir un lenguaje, necesitas decir qué haces con los cuadernos que sobran.

## ¿Para qué?
Separar lo que ya sabes (entrada), lo que haces (pasos) y lo que entregas (salida).

## ¿Cómo?
El pseudocódigo usa palabras y símbolos para explicar pasos. Puedes leerlo en papel: no se pega en una terminal.

```text
recibir total de cuadernos (un entero no negativo)
paquetes ← parte entera de total ÷ 4
sobrantes ← resto de total ÷ 4
mostrar paquetes y sobrantes
```

**Comprueba el resultado.** Con 11 cuadernos haces 2 paquetes y sobran 3. La comprobación es 2 × 4 + 3 = 11. Con 0 obtienes 0 paquetes y 0 sobrantes.

## ¿Cuándo usarlo?
Cuando alguien te explica una tarea de palabra y quieres dejar claro qué debe pasar en cada caso.

## Ponlo en práctica
Cambia el total a 16 y luego a 3. Escribe lo que debería salir antes de seguir los pasos.

<details>
<summary>Comprueba tu respuesta</summary>

Para 16: 4 paquetes y 0 sobrantes. Para 3: 0 paquetes y 3 sobrantes. Si sale un paquete con 3, redondeaste hacia arriba en lugar de tomar la parte entera.

</details>

[Continúa al capítulo 02 →](02-toma-decisiones-y-prueba-los-limites.md)
