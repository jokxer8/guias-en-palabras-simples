# Rectifica tu solución · Capítulo 13

[← Volver al capítulo](../capitulos/13-crea-un-entorno-de-practica-aislado.md) · [Pistas](13-pistas.md)

Crea una nueva carpeta para la práctica. Desde allí ejecuta `py -m venv --without-pip .venv` en Windows con iniciador o `python3 -m venv --without-pip .venv` en Linux/macOS. En el editor, guarda fuera de .venv el archivo `minutos.py`:

~~~python
import sys

print("Entorno aislado:", sys.prefix != sys.base_prefix)
print("Minutos:", 2 * 60)
~~~

En Windows usa `.\.venv\Scripts\python.exe minutos.py` y en Linux/macOS `./.venv/bin/python minutos.py`. Salida esperada:

~~~text
Entorno aislado: True
Minutos: 120
~~~

En una terminal sin otro entorno activo, usa el intérprete base (`py minutos.py` o `python3 minutos.py`). El primer valor debe ser False, el segundo seguirá siendo 120. Explica que la fórmula no cambió: lo distinto es el intérprete. No elimines ni modifiques proyectos existentes.
