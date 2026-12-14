# 09 · Cuenta operaciones y compara tiempos de crecimiento

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-prueba-la-busqueda-binaria-con-datos-ordenados.md) · Siguiente: capítulo 10 (pendiente en el Plan Maestro)

## ¿Por qué?

La misma búsqueda puede sentirse rápida con ocho registros y lenta con miles. Contar trabajo te permite comparar sin depender del reloj.

## ¿Para qué?

Para reconocer crecimiento lineal, logarítmico y cuadrático. Aquí contamos una visita o una revisión de pareja, no instrucciones del procesador.

## ¿Cómo?

Elige qué vas a contar antes de ejecutar. En esta tabla la búsqueda lineal no encuentra el objetivo; la binaria también falla y trabaja sobre datos ya ordenados. La tercera columna cuenta parejas distintas, sin repetir orden.

![8 → 16 elementos → Lineal: 8 → 16 → Binaria: 4 → 5 → Parejas: 28 → 120](../assets/09-recorrido.svg)

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos.

**[ejemplo.py](../ejemplos/09/ejemplo.py)**

```python
def visitas_binarias(datos, objetivo):
    inicio, fin, visitas = 0, len(datos) - 1, 0
    while inicio <= fin:
        medio = (inicio + fin) // 2
        visitas += 1
        if datos[medio] == objetivo:
            break
        if datos[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return visitas

for n in (8, 16):
    datos = list(range(n))
    lineales = sum(1 for _ in datos)  # Escenario: objetivo ausente
    parejas = sum(1 for i in range(n) for j in range(i + 1, n))
    print(n, lineales, visitas_binarias(datos, n), parejas)
```

Ejecuta:

```bash
python3 ejemplo.py
```

Resultado esperado:

```text
8 8 4 28
16 16 5 120
```

## ¿Cuándo usarlo?

Para comparar cómo escala una idea con más datos. Si necesitas segundos reales, mide además con datos representativos.

## Ponlo en práctica

Prueba también una entrada de 32 elementos cambiando la tupla a (8, 16, 32). Antes de ejecutar, predice las visitas de los dos métodos y el número de parejas.

**Comprueba tu resultado:** La fila nueva debe ser `32 32 6 496`. Duplicar la entrada duplicó la búsqueda lineal; la binaria hizo solo una visita más. Las parejas crecen cerca de cuatro veces, no exactamente cuatro.

[Para profundizar: Python: búsqueda por bisección](https://docs.python.org/3/library/bisect.html).
