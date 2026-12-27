# 09 · Cuenta operaciones y compara tiempos de crecimiento

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-prueba-la-busqueda-binaria-con-datos-ordenados.md) · [Siguiente →](10-elige-una-estrategia.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras búsqueda y orden.

Lineal visita n en el caso ausente; binaria descarta un tramo; una pareja no ordenada se cuenta una vez. En Python opcional `def`, `for`, `len`, `//`, `+=` y `range` tienen ejemplos en la guía Python; en papel no se necesitan.

El código Python es opcional: `def` declara función; paréntesis reciben datos; la coma separa elementos y permite guardar varios valores; `len` cuenta elementos; `while` repite, `if/else` decide, `break` sale del bucle, `return` devuelve; `sum(1 for ...)` acumula una unidad por elemento, `_` nombra un valor no utilizado. En `range(i + 1, n)` el límite final no se incluye; `print` muestra valores separados por espacios. Puedes efectuar todo el aprendizaje con papel.

**Predice antes de comprobar:** Predice el efecto de duplicar 4 fichas y después contrasta con el ejemplo.

## Antes de seguir

Compara tres trabajos con ocho fichas: revisar cada una, tachar media lista ordenada en cada paso o juntar cada ficha con todas las que vienen detrás. En el ejemplo opcional, `range(n)` genera los números de 0 a `n - 1` y `//` divide sin conservar la parte decimal. Puedes hacer la comparación con papel antes de usar Python: predice qué cuenta crecerá más al duplicar las fichas.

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

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba tu resultado:** La fila nueva debe ser `32 32 6 496`. Duplicar la entrada duplicó la búsqueda lineal; la binaria hizo solo una visita más. Las parejas crecen cerca de cuatro veces, no exactamente cuatro.

</details>

[Para profundizar: Python: búsqueda por bisección](https://docs.python.org/3/library/bisect.html).

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Cuenta visitas lineales y parejas con 4 fichas. **Aceptación:** Registra por separado visitas y parejas, asegurando que ninguna ficha se empareje consigo misma.

### Intermedia · transfiere

Para n=8 y n=16, compara número de parejas y visitas lineales. **Aceptación:** Compara las dos cantidades de entrada con los conteos de ambos métodos y justifica la diferencia de crecimiento.

### Difícil · decide

Un catálogo estable debe responder ausencias en lista ordenada. Compara 16 y 32 para búsqueda binaria y lineal; no afirmes segundos. **Aceptación:** Explica las unidades contadas, compara los escenarios de 16 y 32 elementos y distingue operaciones de tiempo medido.

**Diagnóstico:** Si el conteo de parejas da n², verifica que no cuenta la propia ficha ni ambas orientaciones.

[Pistas graduales](../practicas/09-pistas-3-0.md) · [Rectifica tu solución](../practicas/09-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Cuenta visitas y parejas únicas de 5 fichas.
- 7 días: Compara 6 y 12 fichas; indica visitas lineales y parejas sin orden.
- 30 días: Busca un ausente mayor que todos en una lista ordenada de 8 y otra de 16, cuenta comparaciones lineales y binarias sin inventar tiempos.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 09–10](../EVALUACION-ACUMULATIVA.md#tramo-09-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 10](10-elige-una-estrategia.md).
