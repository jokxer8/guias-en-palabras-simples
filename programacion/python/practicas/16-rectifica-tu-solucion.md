# 16 · Rectifica tu solución

[← Volver a las prácticas](../capitulos/16-practicas-faciles.md) · [Pistas](16-pistas.md)

Compara decisiones y resultados; no la forma exacta de cada línea.

## Reto 1 · Tarjeta de bienvenida

~~~python
nombre = input("Nombre: ").strip()
if nombre:
    print("Hola,", nombre)
else:
    print("Falta el nombre")
~~~

Si escribes solo espacios, el nombre limpio está vacío. Ana y Luis producen un saludo sin espacios extra. La coma separa argumentos y Python pone un espacio entre ellos.

## Reto 2 · Presupuesto de merienda

~~~python
try:
    meriendas = int(input("Meriendas: "))
    bebidas = int(input("Bebidas: "))
    if meriendas < 0 or bebidas < 0:
        print("Cantidad inválida")
    else:
        total = meriendas * 35 + bebidas * 15
        print("Total:", total)
except ValueError:
    print("Escribe números enteros")
~~~

Dos meriendas y tres bebidas cuestan 70 + 45 = 115. Con cero y cero el total es 0. Si hay un negativo, se muestra el aviso sin calcular; si una conversión falla, se ejecuta el bloque `except`.

## Reto 3 · Turnos de atención

~~~python
try:
    solicitud = int(input("Turnos solicitados: "))
    if solicitud <= 0:
        print("Cantidad inválida")
    elif solicitud > 12:
        print("No hay suficientes turnos")
    else:
        print("Restan:", 12 - solicitud)
except ValueError:
    print("Escribe un número entero")
~~~

3 deja 9; 12 deja 0; 13 se rechaza; cero y negativos son inválidos; «tres» no se convierte. Ordenar las condiciones evita aceptar solicitudes sin sentido.

Repite las 13 entradas de las tablas y anota los resultados observados. Prueba un dato nuevo por reto. Si una comparación falla, cambia una sola regla a la vez y repite.

Verificación: 13/13 entradas coincidieron en procesos independientes de Python 3.12.16 en Linux, tanto con código en memoria como desde los tres archivos físicos.


## Resultados de las tablas (consulta después de predecir)

### Reto 1

| Entrada (escrita por el lector) | Resultado esperado |
|---|---|
| Ana | Hola, Ana |
| Luis con dos espacios al inicio | Hola, Luis |
| Solo espacios | Falta el nombre |

### Reto 2

| Meriendas | Bebidas | Resultado esperado |
|---:|---:|---|
| 2 | 3 | Total: 115 |
| 0 | 0 | Total: 0 |
| -1 | 2 | Cantidad inválida |
| dos | 1 | Escribe números enteros |

### Reto 3

| Solicitud | Resultado esperado |
|---:|---|
| 3 | Restan: 9 |
| 12 | Restan: 0 |
| 13 | No hay suficientes turnos |
| 0 | Cantidad inválida |
| -2 | Cantidad inválida |
| tres | Escribe un número entero |

Si no coinciden, registra la primera discrepancia, comprueba la regla y repite el caso. La evidencia histórica sigue correspondiendo al código y casos originales, no a una observación de estudiantes.


**Comprobación para repetir sin ayuda:** Un saludo con nombre limpio se distingue de una cadena sin caracteres útiles; las cantidades cero en merienda son válidas pero en turnos no. Repite con 1 merienda, 2 bebidas y luego solicitud de exactamente 12; justifica por qué son decisiones distintas.
