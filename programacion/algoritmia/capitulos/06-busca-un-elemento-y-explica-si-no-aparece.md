# 06 · Busca un elemento y explica qué pasa si no aparece

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-divide-un-problema-en-funciones.md) · [Siguiente →](07-ordena-una-lista-pequena-paso-a-paso.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras función y listas vacías.

`=` en una condición pregunta si los valores coinciden; devolver termina la función. Posiciones del ejemplo desde 1; 0 es una señal fuera del rango.

**Predice antes de comprobar:** Predice si visitarás una segunda coincidencia; cambia objetivo por ausente.

Tienes una lista de casilleros asignados y quieres saber dónde está el 23.

## Antes de seguir

La posición sirve para distinguir *dónde* apareció un valor de *cuál* fue el valor. Aquí las posiciones cuentan desde 1. Antes de recorrer la lista, predice si al encontrar el primer 23 hace falta visitar el último: `DEVOLVER` devuelve la posición y da por terminada la búsqueda.

## ¿Por qué?

La lista puede estar desordenada: comparar uno por uno no exige ordenarla.

## ¿Para qué?

Una búsqueda lineal revisa los elementos desde el principio y devuelve la primera coincidencia.

## ¿Cómo?

Prueba el valor de cada posición. Si coincide, termina de inmediato. Si agotas la lista, devuelve 0, que aquí significa «no encontrado» porque contamos posiciones desde 1.

![Ejemplo: 18 | 23 | 31 | 23; 18 no coincide → 23 sí; Primera posición: 2.](../assets/06-recorrido.svg)

Puedes hacer la prueba a mano. Sustituye los datos en cada llamada y anota qué devuelve.

```text
FUNCIÓN buscarPrimeraPosicion(lista, objetivo):
    posición ← 1
    PARA cada valor en lista:
        SI valor = objetivo:
            DEVOLVER posición
        posición ← posición + 1
    DEVOLVER 0

MOSTRAR buscarPrimeraPosicion([18, 23, 31, 23], 23)
```

## ¿Cuándo usarlo?

Úsala en listas pequeñas o sin ordenar. Si buscas muchas veces en datos grandes, valdrá la pena comparar otras estrategias.

## Práctica: comprueba qué cambió

Busca 23, 31 y 99 en la lista del ejemplo. Después busca 23 en una lista vacía.

<details>
<summary>Comprueba tu resultado</summary>

Debes obtener 2, 3, 0 y 0, respectivamente.

</details>

## Un paso más

En el peor caso revisas toda la lista. Varios lenguajes usan índices desde 0: no copies este valor centinela sin adaptar el contrato.

**Fuente de consulta:** [NIST: búsqueda lineal](https://xlinux.nist.gov/dads/HTML/linearSearch.html).

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Busca 4 en [7,4,4] con posiciones desde 1. **Aceptación:** Enumera las comparaciones efectuadas hasta el hallazgo e indica la posición según el conteo solicitado.

### Intermedia · transfiere

Diseña búsqueda para [6,8,9], prueba 9,5 y lista vacía. **Aceptación:** Escribe una regla de búsqueda con contrato de ausencia y traza las tres consultas, incluida lista vacía.

### Difícil · decide

Una función continúa al detectar coincidencia y sobreescribe la posición; el contrato pide primera aparición. Prueba [2,8,2], objetivo 2. **Aceptación:** Identifica el paso que permite sobreescribir una coincidencia y comprueba que la nueva regla conserva la primera sin recorrer más de lo necesario.

**Diagnóstico:** Si devuelve 0 cuando el elemento existe, traza comparación y posición; si devuelve segunda aparición, comprueba parada.

[Pistas graduales](../practicas/06-pistas-3-0.md) · [Rectifica tu solución](../practicas/06-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Busca 9 en [1,9,9] con posiciones desde 1 y cuenta comparaciones.
- 7 días: Busca 5 y 0 en [2,5,8], y en [] declarándose ausente sin índice.
- 30 días: Una lista [A,B,A] devuelve la última A, pero el contrato pide primera. Corrige en papel y prueba también C.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 05–08](../EVALUACION-ACUMULATIVA.md#tramo-05-08). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 07](07-ordena-una-lista-pequena-paso-a-paso.md).
