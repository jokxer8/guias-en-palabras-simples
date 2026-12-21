# Rectifica tu solución · Python 06

[← Capítulo](../capitulos/06-divide-el-trabajo-en-funciones.md)

Compara tu decisión con esta propuesta; no necesitas usar los mismos nombres.

~~~python
def lapices_por_cajas(cajas):
    return cajas * 6

dos = lapices_por_cajas(2)
siete = lapices_por_cajas(7)
ninguna = lapices_por_cajas(0)
print("Dos cajas:", dos)
print("Siete cajas:", siete)
print("Sin cajas:", ninguna)
~~~

Salida esperada:

~~~text
Dos cajas: 12
Siete cajas: 42
Sin cajas: 0
~~~

El valor 0 también es un resultado válido. Si guardaras el valor devuelto en otro sitio, la función no necesitaría saberlo.
