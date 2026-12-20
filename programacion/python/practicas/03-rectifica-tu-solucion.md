# Rectifica tu solución · Python 03

[← Volver a la práctica](../capitulos/03-pide-un-dato-y-conviertelo.md)

Primero prueba tu solución. Esta es una forma de resolverla:

~~~python
respuesta = input("Cuantos paquetes tienes? ")
paquetes = int(respuesta)
lapices = paquetes * 6
print("Lapices:", lapices)
~~~

| Paquetes escritos | Salida esperada |
|---:|---|
| 4 | `Lapices: 24` |
| 0 | `Lapices: 0` |

Si sale `444444`, revisa si multiplicaste el texto que recibiste en vez del entero en `paquetes`. Si usaste otros nombres, está bien: lo importante es convertir antes de calcular.
