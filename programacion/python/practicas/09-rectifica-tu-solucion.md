# Rectifica tu solución · Capítulo 09

[← Capítulo](../capitulos/09-entiende-los-errores-y-valida-entradas.md) · [Pistas](09-pistas.md)

~~~python
try:
    cajas = int(input("Cajas de lápices: "))
    if cajas <= 0:
        print("Necesitas al menos una caja.")
    else:
        print("Lápices:", cajas * 12)
except ValueError:
    print("Escribe un número entero.")
~~~

Con 2 imprime «Lápices: 24». Con 0 imprime «Necesitas al menos una caja.», igual que con cualquier cantidad negativa. Con «dos» imprime «Escribe un número entero.». La cantidad cero es un entero: se rechaza por una regla distinta. Si olvidaste los dos puntos, corrige la sintaxis; si el cálculo se ejecuta incluso cuando la cantidad es negativa, revisa la sangría.
