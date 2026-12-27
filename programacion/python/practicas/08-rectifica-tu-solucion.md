# Rectifica tu solución · Capítulo 08

[← Capítulo](../capitulos/08-lee-y-escribe-archivos-de-texto.md) · [Pistas](08-pistas.md)

Consulta después de intentar el reto. No se exige copiar este código: compara las reglas, las pruebas y la explicación. Si cambias un dato, anticipa primero el resultado y vuelve a probar.

## Fácil · Guarda una nota

~~~python
with open('visita.txt', 'w', encoding='utf-8') as archivo:
    archivo.write('Visita: miércoles')
with open('visita.txt', 'r', encoding='utf-8') as archivo:
    print(archivo.read())
~~~

**Comparación:** Visita: miércoles, tanto en el archivo como en pantalla.

## Intermedia · Guarda un informe de dos líneas

~~~python
grupos = 3
por_grupo = 4
informe = 'Grupos: ' + str(grupos) + '\nTotal: ' + str(grupos * por_grupo)
with open('actividad.txt', 'w', encoding='utf-8') as archivo:
    archivo.write(informe)
with open('actividad.txt', 'r', encoding='utf-8') as archivo:
    print(archivo.read())
~~~

**Comparación:** Grupos: 3 y Total: 12. Tras cambiar a 2: Grupos: 2 y Total: 8; siempre dos líneas.

## Difícil · Comprueba una entrega

~~~python
def comprueba(texto):
    with open('entrega.txt', 'w', encoding='utf-8') as archivo:
        archivo.write(texto)
    with open('entrega.txt', 'r', encoding='utf-8') as archivo:
        recuperado = archivo.read()
    return recuperado == texto

print(comprueba('Ruta A: revisión'))
print(comprueba('Ruta B: acción'))
~~~

**Comparación:** True y True; el archivo termina con Ruta B: acción. Si falla, revisa contenido, ruta y codificación.

Si el resultado difiere, revisa qué paso no satisface el criterio y prueba nuevamente con los mismos datos. Una alternativa es válida si respeta los mismos casos, límites y restricciones.

**Verificación (27/12/2026):** 4 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Si el archivo conserva dos informes en vez de dos líneas, has usado acumulación en lugar de reemplazo o escribiste dos veces. Prueba el informe con 5 grupos, reabre y luego con 0 en la copia desechable; comprueba texto exacto, no solo pantalla.
