# Rectifica tu solución · Capítulo 07

[← Capítulo](../capitulos/07-organiza-datos-con-listas-y-diccionarios.md) · [Pistas](07-pistas.md)

Consulta después de intentar el reto. No se exige copiar este código: compara las reglas, las pruebas y la explicación. Si cambias un dato, anticipa primero el resultado y vuelve a probar.

## Fácil · Lee una agenda

~~~python
consulta = ['Ana', 'Sol', 'Leo']
citas = {'Ana': 2, 'Sol': 0}
print(consulta[0], len(consulta))
for nombre in consulta:
    if nombre in citas:
        print(nombre, citas[nombre])
    else:
        print(nombre, 'sin registro')
~~~

**Comparación:** Ana 3; Ana 2; Sol 0; Leo sin registro. Añadir Leo con 0 cambia solo su estado.

## Intermedia · Cuenta turnos

~~~python
consultas = ['lunes', 'martes', 'viernes', 'lunes']
cupos = {'lunes': 5, 'viernes': 0}
activos = 0
agotados = 0
desconocidos = 0
for dia in consultas:
    if dia not in cupos:
        desconocidos += 1
    elif cupos[dia] == 0:
        agotados += 1
    else:
        activos += 1
print(activos, agotados, desconocidos)
~~~

**Comparación:** 2 1 1; lista vacía 0 0 0; solo martes 0 0 1. No consultar la clave desconocida protege de KeyError.

## Difícil · Encargo de inventario

~~~python
def resumen(consulta, inventario):
    total = 0
    faltantes = 0
    for nombre in consulta:
        if nombre in inventario:
            total += inventario[nombre]
        else:
            faltantes += 1
    return total, faltantes

inventario = {'radio': 4, 'cable': 0}
print(resumen(['radio', 'llave', 'cable', 'radio'], inventario))
print(resumen([], inventario))
~~~

**Comparación:** (8, 1) y (0, 0). El cero existe; repetir radio cuenta dos solicitudes. `return total, faltantes` devuelve dos valores juntos; los paréntesis de la salida representan esa pareja.

Si el resultado difiere, revisa qué paso no satisface el criterio y prueba nuevamente con los mismos datos. Una alternativa es válida si respeta los mismos casos, límites y restricciones.

**Verificación (27/12/2026):** 4 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Separa las tres clases de turno; los dos lunes se cuentan dos veces, no se deduplican. Para la función repite con consulta radio, radio, llave y cambia radio a 2; primero total conocido, luego faltantes. No uses cero como sustituto de ausencia de clave.
