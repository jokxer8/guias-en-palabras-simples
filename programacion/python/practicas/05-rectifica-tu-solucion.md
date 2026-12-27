# Rectifica tu solución · Python 05

[← Volver a la práctica](../capitulos/05-repite-instrucciones-con-for.md) · [Pistas](./05-pistas.md)

Consulta la propuesta después de resolver. Puedes usar otros nombres y estructuras si respetan los requisitos. Ejecuta y compara cada caso con tu predicción. Una solución vista no demuestra autonomía: vuelve a intentar otro caso sin ayuda.

## Fácil · Etiquetas del taller

~~~python
bolsas = [2, 5, 1]
for kits in bolsas:
    etiquetas = kits * 3
    print("Etiquetas:", etiquetas)
print("Conteo terminado")
~~~

Salen 6, 15, 3 y el cierre; con [] solo aparece el cierre.


## Intermedia · Control de materiales

~~~python
cantidades = [4, -2, 0, 6]
for cantidad in cantidades:
    if cantidad < 0:
        print("Cantidad invalida")
    else:
        print("Piezas:", cantidad * 2)
print("Revision terminada")
~~~

En orden: 8 piezas, aviso, 0 piezas, 12 piezas y un cierre. La segunda sangría indica que el `if` está dentro de `for`.


## Difícil · Recuento defectuoso

~~~python
grupos = [3, 0, 2]
for cantidad in grupos:
    print("Libros:", cantidad * 5)
print("Informe terminado")
~~~

Salen 15, 0, 10 y un cierre. Con [] solo el cierre; con [0], 0 y cierre. La sangría anterior hacía que el cierre se repitiera dentro de cada vuelta.

**Rectificación:** conserva resultado observado, explicación de discrepancias y corrección. Si tu respuesta no cumple un requisito, cambia una cosa y vuelve a comprobar. Validación: 6 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Con [] no se ejecuta ninguna vuelta; solo se muestra el cierre. Si la cantidad 0 produce un rechazo, revisa la condición, no el bucle. Repite control de materiales con [0, 2, -1].
