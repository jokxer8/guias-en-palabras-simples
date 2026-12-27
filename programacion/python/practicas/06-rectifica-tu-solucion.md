# Rectifica tu solución · Python 06

[← Volver a la práctica](../capitulos/06-divide-el-trabajo-en-funciones.md) · [Pistas](./06-pistas.md)

Consulta la propuesta después de resolver. Puedes usar otros nombres y estructuras si respetan los requisitos. Ejecuta y compara cada caso con tu predicción. Una solución vista no demuestra autonomía: vuelve a intentar otro caso sin ayuda.

## Fácil · Lápices por cajas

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

Salen 12, 42 y 0, respectivamente. Cero también es válido.


## Intermedia · Precio de varias bolsas

~~~python
def costo(cantidad):
    return cantidad * 5

pedidos = [2, 0, 4]
for cantidad in pedidos:
    importe = costo(cantidad)
    print("Total:", importe)
print("Fin de pedidos")
~~~

Salen 10, 0, 20 y el cierre. Si la lista es vacía, solo el cierre. El cálculo ocurre dentro de la función.


## Difícil · Una cuenta que no puede reutilizarse

~~~python
def costo(cantidad):
    return cantidad * 3

importe = costo(4)
print("Con envio:", importe + 2)
~~~

Antes, `print` muestra el número pero la función termina sin devolverlo: el valor asignado es `None`. Sumar None y un entero desencadena `TypeError`. Con `return` se obtiene 14 y, al cambiar a 0, 2.

**Rectificación:** conserva resultado observado, explicación de discrepancias y corrección. Si tu respuesta no cumple un requisito, cambia una cosa y vuelve a comprobar. Validación: 6 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Si importe contiene None, la función terminó sin return. El mensaje de la función no equivale a un dato que puedas sumar. Repite con 5 unidades y precio 3, envío 2; después con 0.
