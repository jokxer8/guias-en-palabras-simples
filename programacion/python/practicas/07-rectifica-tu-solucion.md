# Rectifica tu solución · Capítulo 07

[← Capítulo](../capitulos/07-organiza-datos-con-listas-y-diccionarios.md) · [Pistas](07-pistas.md)

~~~python
consulta = ["revistas", "novelas", "mapas"]
inventario = {"novelas": 4, "revistas": 0}

for producto in consulta:
    if producto in inventario:
        print(producto, inventario[producto])
    else:
        print(producto, "no registrado")
~~~

Esperas tres líneas: revistas 0, novelas 4 y mapas no registrado. Agrega el par `"mapas": 2` separado por una coma dentro de las llaves. Solo cambia la tercera línea, a mapas 2. Si el cero se confunde con un nombre ausente, revisa la comprobación de la clave en lugar de la cantidad.
