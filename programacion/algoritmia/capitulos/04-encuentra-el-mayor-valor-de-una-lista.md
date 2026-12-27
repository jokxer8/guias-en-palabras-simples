# 04 · Recorre una lista y encuentra su mayor valor

[Anterior](03-repite-pasos-con-un-contador.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](05-divide-un-problema-en-funciones.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras contador y condición.

`[]` agrupa elementos; coma separa valores; `>` compara; `PARA` recorre cada dato; las comillas delimitan un texto.

**Predice antes de comprobar:** Predice qué cambia al agregar −1 al final; explica por qué iniciar en 0 es incorrecto.

Tienes una lista de cambios de saldo y quieres saber cuál fue el mayor. Si todos son negativos, empezar en cero te daría un resultado que nunca apareció.

## Antes de seguir

En el capítulo anterior, el contador guardaba cuántas entregas llevabas. Ahora `mayor` guarda otro dato que cambia durante el recorrido: el mejor valor visto. Si las dos primeras cifras son −8 y −3, −3 gana porque está más cerca de cero. La comparación debe elegir entre datos reales, no empezar inventando un cero.

## ¿Por qué?

Guardar el mayor visto evita ordenar toda la lista solo para responder una pregunta.

## ¿Para qué?

Sirve para obtener el máximo de datos comparables con un solo recorrido.

## ¿Cómo?

El primer valor es la referencia inicial. Cada vez que lees otro, lo sustituyes solo si el nuevo dato es mayor. En una lista vacía fallaría intentar leer el primero; por eso se comprueba antes.

![Recorrido de ejemplo: −8, −3, −5; Mayor −8 → −3 → −3; Resultado −3.](../assets/04-recorrido.svg)

Usa papel y lápiz. Las flechas significan «guarda este valor»; cada bloque indentado pertenece a la instrucción anterior.

```text
lista ← [-8, -3, -5]
SI la lista está vacía:
    MOSTRAR "Sin datos"
SI NO:
    mayor ← primer elemento
    PARA cada dato después del primero:
        SI dato > mayor:
            mayor ← dato
    MOSTRAR mayor
```

## ¿Cuándo usarlo?

Úsalo cuando necesitas el valor más alto, no el orden completo. Acuerda qué devolver si no hay datos.

## Pruébalo tú

Simula `[-8, -3, -5]`, `[4, 4]`, `[7]` y `[]`. Anota cuándo cambia `mayor`.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** Los resultados son `-3`, `4`, `7` y `Sin datos`.

</details>

## Un paso más

Con `n` entradas no vacías haces `n − 1` comparaciones. Si buscas también la primera posición del máximo, conserva su índice y no cambies ante un empate.

**Para consultar:** [Diccionario de algoritmos del NIST](https://xlinux.nist.gov/dads/HTML/algorithm.html)

## Tres retos independientes

Para la práctica difícil, las tres clases de lista son [1,5], [-4,-6] y [].

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Halla mayor de [-9,-2,-7], registra cada actualización. **Aceptación:** Registra el valor del máximo provisional después de leer cada elemento, justificando las comparaciones.

### Intermedia · transfiere

Diseña y prueba máximo de [5,5,1], [8] y []. **Aceptación:** Escribe una regla única y registra las salidas de lista con empate, de un elemento y vacía; explica qué tratamiento evita acceder a un dato inexistente.

### Difícil · decide

Un cálculo devuelve 0 para [-4,-6]; localiza la decisión incorrecta y prueba lista positiva, negativa y vacía. **Aceptación:** Localiza la inicialización que produce un valor ajeno a los datos y prueba tu corrección con las tres clases de lista solicitadas.

**Diagnóstico:** Si aparece un máximo ausente, comprueba inicialización y lista vacía.

[Pistas graduales](../practicas/04-pistas-3-0.md) · [Rectifica tu solución](../practicas/04-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Mayor de [-8,-3,-11] con traza.
- 7 días: Traza máximo de [2,7,7,3] y [] indicando cuándo tampoco existe primera comparación.
- 30 días: Una lista de temperaturas [-12,-5] da 0. Identifica por qué y prueba con [-12,-5], [3,6] y [].

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 01–04](../EVALUACION-ACUMULATIVA.md#tramo-01-04). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar máximo provisional, lista vacía y negativos y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](01-datos-pasos-y-resultado.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 05](05-divide-un-problema-en-funciones.md).
