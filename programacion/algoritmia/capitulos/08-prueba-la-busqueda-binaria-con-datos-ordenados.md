# 08 · Prueba la búsqueda binaria con datos ordenados

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-ordena-una-lista-pequena-paso-a-paso.md) · [Siguiente →](09-cuenta-operaciones.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras búsqueda lineal y orden.

`piso` baja al entero inferior; `≤` permite mirar intervalo unitario; `centro+1` excluye lo examinado; `-1` indica ausencia al contar desde cero.

**Predice antes de comprobar:** Predice límites al buscar un valor menor que el centro, luego repite para ausente.

Si una lista ya está ordenada, no necesitas leer todos sus números para encontrar uno.

## Antes de seguir

`izquierda` y `derecha` marcan las posiciones que todavía pueden contener el dato; las dos se incluyen. `piso` se queda con el entero inferior si la división del centro da decimal. Si el valor del centro es demasiado pequeño, ya sabes que tampoco sirve ninguno a su izquierda: marca qué posiciones conservarías.

## ¿Por qué?

Al mirar el centro puedes descartar media lista. Eso solo es seguro cuando los valores siguen un orden.

## ¿Para qué?

La búsqueda binaria devuelve un índice válido o indica que no encontró el valor. En este ejemplo los índices empiezan en cero y −1 significa «no encontrado».

## ¿Cómo?

Empieza con izquierda = 0 y derecha = último índice. Si el centro es menor que el objetivo, busca a la derecha; si es mayor, busca a la izquierda. Para 18 en [4, 9, 12, 18, 25], comparas primero con 12 y luego con 18.

![4 · 9 · 12 · 18 · 25 → 18 > 12: ve a la derecha → 18 en el índice 3](../assets/08-recorrido.svg)

```pseudocode
FUNCIÓN buscar(datos, objetivo):
    izquierda ← 0
    derecha ← longitud(datos) - 1
    MIENTRAS izquierda ≤ derecha:
        centro ← izquierda + piso((derecha - izquierda) / 2)
        SI datos[centro] = objetivo: DEVOLVER centro
        SI datos[centro] < objetivo:
            izquierda ← centro + 1
        SI NO:
            derecha ← centro - 1
    DEVOLVER -1
```

## ¿Cuándo usarlo?

Úsala si los datos ya están ordenados o piensas hacer muchas búsquedas sobre ellos. Si están desordenados y solo buscas una vez, una búsqueda lineal puede ser la opción más sencilla.

## Práctica: comprueba el resultado

Busca 18 y 17 en [4, 9, 12, 18, 25]. Repite con una lista vacía y con [4] buscando 4.

<details>
<summary>Comprueba tu resultado</summary>

18 devuelve 3. Para 17 comparas 12 y 18, se cruzan los límites y obtienes −1. La lista vacía también devuelve −1; [4] devuelve 0.

</details>

## Un paso más

Con repetidos, el índice encontrado puede no ser el primero. No uses este ejemplo para buscar la primera aparición sin adaptarlo.

**Fuente de consulta:** [NIST: búsqueda binaria](https://xlinux.nist.gov/dads/HTML/binarySearch.html).

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Busca 9 en [2,5,9,12,20] y anota centros. **Aceptación:** Registra límites, centro y comparación de cada vuelta hasta resolver la consulta.

### Intermedia · transfiere

Busca 8 y 20 en la lista anterior; incluye caso vacío. **Aceptación:** Traza las dos consultas y el caso vacío, indicando índice o señal de ausencia conforme al contrato.

### Difícil · decide

Alguien aplica binaria a [12,2,9,5]; detecta requisito incumplido y ofrece método que no altere original. **Aceptación:** Explica el requisito de orden y propone una forma de buscar que preserve la lista original; aclara a qué lista pertenece cualquier posición devuelta.

**Diagnóstico:** Si la búsqueda no termina, comprueba que el intervalo disminuye en cada paso.

[Pistas graduales](../practicas/08-pistas-3-0.md) · [Rectifica tu solución](../practicas/08-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Busca 10 en [1,5,10,14,18] con índices desde cero.
- 7 días: Busca 4 y 18 en esa lista y [] usando intervalo válido.
- 30 días: Una lista [14,2,18,5] no está ordenada; elige método para buscar 18 y mantener posiciones del original.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 05–08](../EVALUACION-ACUMULATIVA.md#tramo-05-08). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar búsqueda binaria, intervalo, centro y precondición de orden y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](05-divide-un-problema-en-funciones.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 09](09-cuenta-operaciones.md).
