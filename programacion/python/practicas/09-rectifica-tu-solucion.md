# Rectifica tu solución · Capítulo 09

[← Capítulo](../capitulos/09-entiende-los-errores-y-valida-entradas.md) · [Pistas](09-pistas.md)

Consulta después de intentar el reto. No se exige copiar este código: compara las reglas, las pruebas y la explicación. Si cambias un dato, anticipa primero el resultado y vuelve a probar.

## Fácil · Recibe una cantidad

~~~python
try:
    cajas = int(input('Cajas: '))
    if cajas > 0:
        print('Lápices:', cajas * 12)
    else:
        print('Necesitas al menos una caja.')
except ValueError:
    print('Escribe un entero.')
~~~

**Comparación:** 24 lápices para 2, mínimo para 0 y -1, entero para dos.

## Intermedia · Recupera un pedido

~~~python
try:
    with open('pedido.txt', 'r', encoding='utf-8') as archivo:
        cantidad = int(archivo.read())
    if cantidad < 0:
        print('Cantidad negativa')
    else:
        print('Total:', cantidad * 2)
except FileNotFoundError:
    print('Archivo ausente')
except ValueError:
    print('Cantidad no entera')
~~~

**Comparación:** Archivo ausente; Total: 6; Cantidad negativa; Cantidad no entera, respectivamente.

## Difícil · Diagnostica una regla

~~~python
def acepta(texto):
    try:
        cantidad = int(texto)
        if cantidad >= 1 and cantidad <= 5:
            return True
        print('Fuera del intervalo')
        return False
    except ValueError:
        print('No es entero')
        return False

print(acepta(input('Solicitudes: ')))
~~~

**Comparación:** 1 y 5: True; 0 y 6: Fuera del intervalo y False; uno: No es entero y False. `>=` significa mayor o igual y `and` exige las dos condiciones.

Si el resultado difiere, revisa qué paso no satisface el criterio y prueba nuevamente con los mismos datos. Una alternativa es válida si respeta los mismos casos, límites y restricciones.

**Verificación (27/12/2026):** 13 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** El caso de pedido.txt inexistente nunca llama int, mientras que tres sí llega a conversión y la excepción es ValueError. Repite con archivo de contenido 0, permitido por la regla intermedia, y compara con -1, rechazado.
