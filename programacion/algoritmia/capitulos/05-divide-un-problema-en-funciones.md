# 05 · Divide un problema en funciones

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-encuentra-el-mayor-valor-de-una-lista.md) · [Siguiente](06-busca-un-elemento-y-explica-si-no-aparece.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras entrada y salida, recorrer un conjunto.

Una función es una tarea con nombre; paréntesis contienen parámetros y coma los separa; `DEVOLVER` entrega el resultado a quien llama. `×` multiplica.

**Predice antes de comprobar:** Calcula antes de leer el resultado y cambia solo precioPorUnidad.

En una feria, el precio de una impresión es el mismo para todos, pero cada pedido tiene una cantidad distinta.

## Antes de seguir

Escribe primero la regla en palabras: «cantidad de impresiones por precio de una impresión». En `costoImpresion(3, 5)`, el primer dato toma el lugar de `cantidad` y el segundo el de `precioPorUnidad`. La función devuelve 15; solo `MOSTRAR`, que ya usaste antes, hace visible ese número.

## ¿Por qué?

Si escribes la regla en varios lugares, es fácil corregir uno y olvidar otro.

## ¿Para qué?

Una función reúne una tarea pequeña que puedes usar y comprobar por separado.

## ¿Cómo?

Dale un nombre que diga qué calcula. Sus parámetros son los datos que recibe. «DEVOLVER» entrega el resultado al paso que la llamó; no equivale a mostrarlo.

![Ejemplo: 3 impresiones × 5; costoImpresion(3, 5); Devuelve 15.](../assets/05-recorrido.svg)

Puedes hacer la prueba a mano. Sustituye los datos en cada llamada y anota qué devuelve.

```text
FUNCIÓN costoImpresion(cantidad, precioPorUnidad):
    DEVOLVER cantidad × precioPorUnidad

pedidoA ← costoImpresion(3, 5)
pedidoB ← costoImpresion(0, 5)
MOSTRAR pedidoA, pedidoB
```

## ¿Cuándo usarlo?

Úsala cuando puedas describir una tarea con una entrada y una salida: calcular un importe o comprobar una regla.

## Práctica: comprueba qué cambió

Calcula un pedido de 7 impresiones a 4. Luego prueba 0 impresiones a 4.

<details>
<summary>Comprueba tu resultado</summary>

Los resultados son 28 y 0. La misma regla también produce 15 para el pedido de 3 a 5.

</details>

## Un paso más

Decide por separado qué hacer con cantidades negativas. Aquí las entradas son enteros no negativos; la regla de validación no está implementada.

**Fuente de consulta:** [Diccionario de algoritmos del NIST](https://xlinux.nist.gov/dads/HTML/algorithm.html).

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Calcula costo de 4 carpetas a 9 en papel. **Aceptación:** Indica los dos argumentos, la operación y el valor que devuelve la función.

### Intermedia · transfiere

Escribe función minutosDeViaje(viajes,minutosPorViaje) y prueba 3,12 y 0,12. **Aceptación:** Escribe la función reutilizable y una tabla de argumentos y salidas para los dos casos.

### Difícil · decide

Un programa imprime el costo pero lo necesita luego para sumar dos pedidos; corrige el diseño y prueba 2×6 y 5×6. **Aceptación:** Separa cálculo de presentación y comprueba que la llamada entrega valores reutilizables al paso que realiza la suma.

**Diagnóstico:** Si un resultado no se puede reutilizar, separa mostrar de devolver.

[Pistas graduales](../practicas/05-pistas-3-0.md) · [Rectifica tu solución](../practicas/05-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Precio de 7 carpetas a 8; define entradas y valor devuelto.
- 7 días: Una función calcula cajas completas: usa 17 artículos de 4 por caja y 0 artículos. Explica sus resultados y cómo se reutilizan.
- 30 días: Una función imprime el precio de 3×8 y otra parte necesita sumar ese precio a 2×8. Cambia el diseño sin duplicar el cálculo.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 05–08](../EVALUACION-ACUMULATIVA.md#tramo-05-08). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 06](06-busca-un-elemento-y-explica-si-no-aparece.md).
