# Rectifica tu solución · Capítulo 12

[← Capítulo](../capitulos/12-separa-un-programa-en-modulos.md) · [Pistas](12-pistas.md)

Consulta después de intentar el reto. No se exige copiar este código: compara las reglas, las pruebas y la explicación. Si cambias un dato, anticipa primero el resultado y vuelve a probar.

## Fácil · Reutiliza una fórmula

Guarda cada bloque en un archivo distinto, con el nombre indicado, dentro de la misma carpeta. Ejecuta el archivo principal desde la terminal situada en ella.

**materiales.py**

~~~python
def hojas(participantes):
    return participantes * 2
if __name__ == '__main__':
    print('Prueba:', hojas(3))
~~~

**prepara_clase.py**

~~~python
import materiales
print('Hojas:', materiales.hojas(5))
~~~

**Comparación:** Directa Prueba: 6; importada Hojas: 10; cero Hojas: 0.

## Intermedia · Mantén una regla compartida

**capacidad.py**

~~~python
def personas(mesas):
    return mesas * 4
~~~

**sala_a.py**

~~~python
import capacidad
print(capacidad.personas(3))
~~~

**sala_b.py**

~~~python
import capacidad
print(capacidad.personas(7))
~~~

**Comparación:** 12 y 28; cambiar 4 por 5 en el módulo da 15 y 35 sin editar consumidores.

## Difícil · Entrega un pequeño lector modular

**reglas_pedidos.py**

~~~python
def unidades(texto):
    try:
        cantidad = int(texto)
        if cantidad >= 0:
            return cantidad
    except ValueError:
        return 0
    return 0
~~~

**informe_pedidos.py**

~~~python
import csv
import reglas_pedidos
total = 0
with open('pedidos.csv', 'r', encoding='utf-8', newline='') as archivo:
    for fila in csv.reader(archivo):
        if len(fila) == 2:
            total += reglas_pedidos.unidades(fila[1])
print('Total:', total)
~~~

**Comparación:** Total: 5; vacío Total: 0; unidades('0') devuelve 0. Si el archivo falta, el lector falla explícitamente; no representa falta de datos como total cero.

Si el resultado difiere, revisa qué paso no satisface el criterio y prueba nuevamente con los mismos datos. Una alternativa es válida si respeta los mismos casos, límites y restricciones.

**Verificación (27/12/2026):** 9 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Si el consumidor muestra «Prueba» al importar, una impresión quedó fuera del bloque __main__. Cambia la nueva regla compartida a cinco piezas por caja y prueba dos consumidores; ambos deben usar la única función.
