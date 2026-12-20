# Rectifica tu solución · Python 04

[← Volver a la práctica](../capitulos/04-toma-decisiones-con-if.md)

Aquí el límite cambió. `cantidad < 1` rechaza cualquier entero menor que uno, incluido el cero. El cálculo se hace solo en la otra ruta.

~~~python
respuesta = input("Cuantas boletas quieres? ")
cantidad = int(respuesta)
if cantidad < 1:
    print("Debes pedir al menos una boleta.")
else:
    total = cantidad * 8
    print("Total:", total, "pesos")
~~~

Con `-1` y `0` debes ver el aviso; con `1`, `Total: 8 pesos`. Si 0 pasa, tal vez conservaste `< 0` del ejemplo anterior. Si 1 no pasa, vuelve a leer cuándo es verdadera la condición.
