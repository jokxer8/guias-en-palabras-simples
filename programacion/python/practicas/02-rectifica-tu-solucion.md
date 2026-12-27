# Rectifica tu solución · Python 02

[← Volver a la práctica](../capitulos/02-guarda-datos-y-calcula-un-resultado.md) · [Pistas](./02-pistas.md)

Consulta la propuesta después de resolver. Puedes usar otros nombres y estructuras si respetan los requisitos. Ejecuta y compara cada caso con tu predicción. Una solución vista no demuestra autonomía: vuelve a intentar otro caso sin ayuda.

## Fácil · Entradas de evento

~~~python
entradas = 6
precio_por_entrada = 5
total = entradas * precio_por_entrada
print("Total de las entradas:", total, "pesos")
~~~

Con seis sale 30; con cero sale 0. La misma fórmula funciona con los dos valores.


## Intermedia · Inventario de sillas

~~~python
filas = 4
sillas_por_fila = 7
retiradas = 3
total = filas * sillas_por_fila
disponibles = total - retiradas
print("Sillas disponibles:", disponibles)
~~~

Con tres retiradas quedan 25; con cero, 28. El total previo no se altera.


## Difícil · Factura equivocada

~~~python
precio = 4
articulos = 3
total = precio * articulos
print("Total:", total, "pesos")
~~~

La cadena `"4"` se repite tres veces. El entero 4 multiplica numéricamente. Se comprueba `Total: 12 pesos` y `Total: 0 pesos`.

**Rectificación:** conserva resultado observado, explicación de discrepancias y corrección. Si tu respuesta no cumple un requisito, cambia una cosa y vuelve a comprobar. Validación: 6 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Una cantidad 0 debe producir importe 0, no texto vacío. Para reconocer el mismo defecto en otro caso, prueba 2 artículos de precio 11 entero y luego texto "11"; solo la primera representación es apropiada para la cuenta.
