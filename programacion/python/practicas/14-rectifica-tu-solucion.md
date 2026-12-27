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


## Rectificación de las actividades fácil y difícil

Fácil: calcula 0 × 8 y 3 × 8 en papel. La función puede retornar cajas * 8, con expectativas 0 y 24 en dos métodos separados (mismo esquema del ejemplo). Difícil: contrato de 7 pesos por pase: expectativas 0, 21 y 35. Una función con factor 6 falla en los casos positivos; una expectativa de 20 para tres falla aunque la regla sea correcta. No cambies ambos archivos a la vez: compara primero con el contrato y corrige solo el elemento incoherente. La prueba cero no distingue ambos factores.

Las variantes especificadas se comprobaron en Linux mediante el [verificador de prácticas 13–18](../../../herramientas/verificar_python_13_18.py). Consulta el estado y el alcance exacto en el capítulo; la observación pedagógica permanece pendiente.


**Comprobación para repetir sin ayuda:** En la mutación de cinco botellas, el caso cero aún pasa. Elige un caso positivo distinto (5 cajas) con expectativa independiente de 30 y confirma que detecta 25. Una prueba sobre la misma fórmula errónea puede concordar sin descubrir el error.
