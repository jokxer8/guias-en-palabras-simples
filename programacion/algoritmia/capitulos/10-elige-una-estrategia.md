# 10 · Elige una estrategia y justifica sus límites

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-cuenta-operaciones.md) · [Siguiente →](11-practicas-faciles-comprueba-pasos-y-resultados.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras coste de preparación y búsqueda.

`sorted` crea copia; `in` comprueba existencia; `bisect_left` halla una posición de inserción, no confirma igualdad. El `and` corto evita consultar índice fuera de rango. Python opcional: consulta su guía si necesitas ejecutar.

El ejemplo opcional `from bisect import bisect_left` incorpora una función de biblioteca estándar; `for consulta in (...)` recorre cada consulta, `len` cuenta posiciones; `and` solo lee el segundo operando si el primero es cierto, evitando índice fuera del límite; `==` compara igualdad, no asigna; `print` muestra los tres valores. Puedes resolverlo todo con papel.

**Predice antes de comprobar:** Predice consulta mayor al último valor y cambia la lista original sin actualizar copia.

## Antes de seguir

En la búsqueda lineal del capítulo 06 no había preparación; la binaria del 08 necesitaba orden. Aquí `in` pregunta si el valor existe y `sorted` devuelve otra lista ordenada sin cambiar la original. `bisect_left` devuelve una posición de inserción, no una confirmación. Predice qué ocurre si el número entraría justo después de la última ficha.

## ¿Por qué?

Ordenar una lista para hacer una sola búsqueda puede ser trabajo de más. Si buscas muchas veces en la misma lista, puede convenir ordenar una vez.

## ¿Para qué?

Para defender una decisión según tus datos: si cambian, si ya están ordenados y cuántas veces los consultas.

## ¿Cómo?

Compara las visitas con las mismas consultas. Luego evalúa, por separado, el costo de preparar la lista. La búsqueda binaria necesita orden; ordenar una copia conserva el orden original. Si necesitas solo pertenencia y no orden, también puedes evaluar un conjunto. En el código, `bisect_left` indica dónde entraría un valor: comprueba ese índice antes de acceder y verifica que el dato sea igual al que buscas.

![¿Ya está ordenada? → No y busco una vez: lineal → Muchas consultas: evalúa ordenar → Compara preparación + consultas](../assets/10-recorrido.svg)

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos.

**[ejemplo.py](../ejemplos/10/ejemplo.py)**

```python
from bisect import bisect_left

original = [8, 1, 6, 3, 7, 4]
ordenada = sorted(original)

for consulta in (2, 9, 8, 6):
    posicion = bisect_left(ordenada, consulta)
    binaria = posicion < len(ordenada) and ordenada[posicion] == consulta
    print(consulta, consulta in original, binaria)
```

Ejecuta:

```bash
python3 ejemplo.py
```

Resultado esperado:

```text
2 False False
9 False False
8 True True
6 True True
```

## ¿Cuándo usarlo?

Usa búsqueda lineal para consultas puntuales o datos que cambian constantemente; considera ordenar para consultas repetidas sobre una lista estable. No hay un número universal de consultas donde cambie la decisión.

## Ponlo en práctica

Agrega el dato 9 al final de `original`, conserva las consultas y vuelve a ordenar. Comprueba que los métodos coinciden, aunque no hagan el mismo número de visitas. Para comprobar el costo con números, reutiliza los contadores del capítulo 09 y registra cuántas consultas harías antes de tener que ordenar otra vez.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba tu resultado:** Las dos columnas de resultados deben dar `False, True, True, True` en ese orden. Si ordenas solo al inicio y luego cambias la lista original, la copia queda desactualizada.

</details>

[Para profundizar: Python: búsqueda por bisección](https://docs.python.org/3/library/bisect.html).

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Busca 7 en [4,7,1] sin ordenar y explica la decisión. **Aceptación:** Elige una estrategia para la consulta e indica qué elementos se inspeccionarían y por qué no necesitas preparación adicional.

### Intermedia · transfiere

Compara 30 consultas en catálogo estable y desordenado frente a una sola. **Aceptación:** Indica los costos de preparación y de consulta para ambos escenarios, sin afirmar un punto de equilibrio no medido.

### Difícil · decide

Lista ordenada [2,5,8], consulta 9. Diagnostica acceso directo a índice de inserción. **Aceptación:** Traza el índice que resulta de buscar fuera del conjunto, identifica el límite válido y diseña una condición que evite el acceso incorrecto.

**Diagnóstico:** Si difieren las consultas, comprueba si la copia representa los datos vigentes.

[Pistas graduales](../practicas/10-pistas-3-0.md) · [Rectifica tu solución](../practicas/10-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Busca 6 en [8,6,3] sin ordenar; registra visitas.
- 7 días: Una lista de 10 nombres no ordenados recibe una consulta por día o 40 seguidas; indica qué costo medirías antes de ordenar.
- 30 días: Para [3,6,10] y objetivo 12, calcula índice de inserción y la condición previa a leer un elemento.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 09–10](../EVALUACION-ACUMULATIVA.md#tramo-09-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar elección de estrategia, costo de preparación y límite de inserción y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](09-cuenta-operaciones.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 11](11-practicas-faciles-comprueba-pasos-y-resultados.md).
