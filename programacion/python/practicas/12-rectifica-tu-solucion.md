# Rectifica tu solución · Capítulo 12

[← Volver al capítulo](../capitulos/12-separa-un-programa-en-modulos.md) · [Pistas](12-pistas.md)

Guarda los archivos juntos en una carpeta de práctica y ejecútalos por separado.

## materiales.py

~~~python
def hojas(participantes):
    return participantes * 2

if __name__ == "__main__":
    print("Prueba:", hojas(3))
~~~

Al ejecutar directamente aparece `Prueba: 6`.

## prepara_clase.py

~~~python
import materiales

print("Hojas:", materiales.hojas(5))
~~~

Debe imprimirse únicamente `Hojas: 10`. Si cambias cinco por cero, `Hojas: 0`. La fórmula reside en el módulo, no en el archivo principal. Revisa que la prueba no aparezca durante la importación y explica cómo los nombres especiales de Python permiten distinguir esos dos usos.
