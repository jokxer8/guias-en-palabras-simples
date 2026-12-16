# Rectifica tu solución · Pedidos con hora repetida

[Volver al enunciado](../capitulos/13-practicas-dificiles-disena-y-defiende-una-solucion-completa.md) · [Volver a las pistas](./13-pistas.md)

Llegan P3 a las 09:00, P1 a las 08:30 y P2 a las 09:00. El orden debe ser P1, P3, P2. Consultar P2 devuelve sus datos; X no existe.

Guarda el ejemplo en un archivo y ejecútalo con Python 3. Usa una carpeta de práctica propia.

```python
def preparar(pedidos):
    indice = {}
    for codigo, minuto in pedidos:
        if codigo in indice:
            raise ValueError("Código repetido")
        indice[codigo] = minuto
    orden = sorted(pedidos, key=lambda pedido: pedido[1])
    return [p[0] for p in orden], indice

orden, indice = preparar([("P3", 540), ("P1", 510), ("P2", 540)])
assert orden == ["P1", "P3", "P2"]
assert indice.get("P2") == 540 and indice.get("X") is None
assert preparar([]) == ([], {})
try:
    preparar([("P1", 510), ("P1", 540)])
except ValueError:
    pass
else:
    raise AssertionError("El código repetido no fue rechazado")
print("Orden, consulta, lista vacía y duplicados: correctos.")
```

El ordenamiento cuesta O(n log n) y el índice ocupa O(n) memoria adicional. Sirve cuando vas a repetir consultas por código; para una consulta ocasional, recorrer la lista puede bastar.
