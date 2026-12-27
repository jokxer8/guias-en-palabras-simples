# 07 · Ordena una lista pequeña paso a paso

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-busca-un-elemento-y-explica-si-no-aparece.md) · [Siguiente →](08-prueba-la-busqueda-binaria-con-datos-ordenados.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras lista, comparación y repetición.

Índices desde 0; `longitud(datos)-1` es el último índice; `j-1` indica el vecino anterior; `≤` detiene el desplazamiento de iguales; `SALIR` termina la repetición.

`longitud(datos)` devuelve la cantidad de fichas; el último índice es longitud menos uno. `HASTA` incluye el extremo final, por lo que una lista con cero o un elemento no necesita inserciones.

**Predice antes de comprobar:** Predice el primer tramo ordenado y cambia el último dato por el mínimo.

Tienes tres fichas: 7, 3 y 5. Ordénalas sin perder ninguna y dejando claro qué hiciste en cada paso.

## Antes de seguir

`datos[i]` significa «la ficha en la posición `i`», contando desde cero. La primera ficha ya forma un tramo ordenado por sí sola. `i` elige la siguiente ficha; `j` sigue el hueco mientras desplazas valores. Antes de leer el recorrido, señala dónde quedará 3 después de mover 7.

## ¿Por qué?

Para ordenar sin adivinar, mantén ordenada solo la parte que ya revisaste. El resto puede seguir como llegó.

## ¿Para qué?

El ordenamiento por inserción coloca cada número en el lugar que le corresponde dentro del tramo ya ordenado.

## ¿Cómo?

Aparta el número actual. Desplaza una posición a la derecha los números anteriores que sean mayores. Coloca el número apartado en el hueco que queda. Con 7, 3 y 5, primero insertas 3 antes de 7; después insertas 5 entre ambos.

![7 · 3 · 5 → 3 · 7  |  5 → 3 · 5 · 7](../assets/07-recorrido.svg)

```pseudocode
datos ← [7, 3, 5]
PARA i DESDE 1 HASTA longitud(datos) - 1:
    actual ← datos[i]
    j ← i
    MIENTRAS j > 0:
        SI datos[j - 1] ≤ actual:
            SALIR DEL MIENTRAS
        datos[j] ← datos[j - 1]
        j ← j - 1
    datos[j] ← actual
MOSTRAR datos
```

## ¿Cuándo usarlo?

Usa este método para aprender con listas pequeñas o casi ordenadas. En una aplicación con listas grandes, empieza por la función de ordenamiento del lenguaje salvo que tengas una razón para implementar otra.

## Práctica: comprueba el resultado

Haz el recorrido en papel con [4, 2, 4, 1]. Marca qué parte está ordenada después de cada vuelta y comprueba qué pasa con una ficha repetida.

<details>
<summary>Comprueba tu resultado</summary>

Después de insertar 2: [2, 4, 4, 1]. Después de insertar el segundo 4: [2, 4, 4, 1]. Después de insertar 1: [1, 2, 4, 4]. Los dos 4 se conservan.

</details>

## Un paso más

La clave es no desplazar valores iguales. Si dos fichas de 4 llevan nombres distintos, seguirán en su orden original.

**Fuente de consulta:** [NIST: ordenamiento por inserción](https://xlinux.nist.gov/dads/HTML/insertionSort.html).

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Ordena [5,1,3] anotando tramos. **Aceptación:** Anota el tramo ordenado después de cada inserción, conservando todos los valores originales.

### Intermedia · transfiere

Ordena [3a,2,3b,1] por valor sin perder nombres. **Aceptación:** Muestra los estados con sus etiquetas, y verifica el orden relativo de los elementos iguales.

### Difícil · decide

Una variante desplaza también los iguales. Explica qué puede incumplir con [2a,2b] y cómo corregir. **Aceptación:** Demuestra qué ocurre con las dos fichas etiquetadas y qué condición debe respetar el requisito de estabilidad.

**Diagnóstico:** Si falta una ficha al final, verifica qué valor apartaste antes de desplazar.

[Pistas graduales](../practicas/07-pistas-3-0.md) · [Rectifica tu solución](../practicas/07-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Ordena [8,2,4] por inserción y registra tramos.
- 7 días: Ordena [4A,2,4B,1] sin cambiar orden A,B; muestra la búsqueda de 4 en la copia.
- 30 días: Con [3A,3B,1], una condición ≥ altera iguales; detecta la pérdida de estabilidad y cambia la comparación.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 05–08](../EVALUACION-ACUMULATIVA.md#tramo-05-08). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 08](08-prueba-la-busqueda-binaria-con-datos-ordenados.md).
