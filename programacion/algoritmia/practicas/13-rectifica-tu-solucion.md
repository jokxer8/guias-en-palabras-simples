# Rectifica tu solución · Pedidos con hora repetida

[Volver al enunciado](../capitulos/13-practicas-dificiles-disena-y-defiende-una-solucion-completa.md) · [Volver a las pistas](./13-pistas.md)

Llegan P3 a las 09:00, P1 a las 08:30 y P2 a las 09:00. El orden debe ser P1, P3, P2. Consultar P2 devuelve sus datos; X no existe.

**Solución en papel (suficiente para esta guía):** incorpora P3→09:00, P1→08:30 y P2→09:00 en una tabla de tres filas. Ordena por inserción: [P3] → [P1,P3] → [P1,P3,P2]; no desplazas P3 al insertar P2 porque sus horas son iguales. Lee la fila P2 y obtienes 09:00; X no tiene fila. Una lista vacía produce tabla y orden vacíos; si el siguiente pedido repite P1, recházalo antes de modificar la tabla o informa que el conjunto no cumple el contrato. Así se detecta el error de un índice que sobrescribe silenciosamente.

**Código opcional de profundización:** solo si ya aprendiste funciones, listas, diccionarios, desempaquetado, excepciones y pruebas en Python. No necesitas entenderlo ni ejecutarlo para resolver Algoritmia. El ejemplo muestra cómo automatizar el mismo procedimiento; no es el algoritmo de inserción manual.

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

La copia ordenada y la tabla auxiliar conservan el original. El método de inserción en papel puede necesitar una cantidad cuadrática de comparaciones en orden inverso; la implementación opcional usa la ordenación estable de Python, distinta de esa traza. Repite en papel con P4 10:00, P5 08:00, P6 10:00 y después otro P4.
