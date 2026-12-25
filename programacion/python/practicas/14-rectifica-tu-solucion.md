# Rectifica tu solución · Capítulo 14

[← Volver al capítulo](../capitulos/14-comprueba-las-reglas-con-pruebas.md) · [Pistas](14-pistas.md)

## cajas.py

~~~python
def botellas(cajas):
    return cajas * 6
~~~

## prueba_cajas.py

~~~python
import unittest
import cajas

class PruebasCajas(unittest.TestCase):
    def test_dos(self):
        self.assertEqual(cajas.botellas(2), 12)

    def test_cuatro(self):
        self.assertEqual(cajas.botellas(4), 24)

    def test_cero(self):
        self.assertEqual(cajas.botellas(0), 0)
~~~

Ejecuta desde la carpeta de práctica `python3 -B -m unittest -v prueba_cajas` o `py -B -m unittest -v prueba_cajas`. Las tres pruebas deben pasar. Si cambias 6 por 5 en la función, recibirás 10 y 20 en lugar de 12 y 24; las dos primeras pruebas fallarán pero cero seguirá pasando. Corrige la función y vuelve a ejecutar. Así muestras que las pruebas aportan información distinta: el caso cero no detecta el multiplicador erróneo.
