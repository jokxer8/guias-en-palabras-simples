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
