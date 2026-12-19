# 10 · Elige una estrategia y justifica sus límites

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-cuenta-operaciones.md) · [Siguiente →](11-practicas-faciles-comprueba-pasos-y-resultados.md)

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

**Comprueba tu resultado:** Las dos columnas de resultados deben dar `False, True, True, True` en ese orden. Si ordenas solo al inicio y luego cambias la lista original, la copia queda desactualizada.

[Para profundizar: Python: búsqueda por bisección](https://docs.python.org/3/library/bisect.html).
