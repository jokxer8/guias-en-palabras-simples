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


## Rectificación de las actividades fácil y difícil

Fácil: `pyvenv.cfg` dentro de `.venv` indica creación del entorno, no prueba que el archivo propio se ejecutó allí. Guárdalo fuera de `.venv`. Difícil: reproduce el programa de comprobación del ejemplo en una carpeta desechable; las rutas de los intérpretes permiten ejecutar el mismo código, y la comparación de prefijos discrimina el entorno. Si la ruta no existe, verifica primero qué carpeta abrió la terminal y después los archivos de `.venv`. Si existe pero el resultado difiere, comprueba el intérprete elegido antes de modificar el código. El resultado de aislamiento no prueba seguridad de acceso a archivos.

Las variantes especificadas se comprobaron en Linux mediante el [verificador de prácticas 13–18](../../../herramientas/verificar_python_13_18.py). Consulta el estado y el alcance exacto en el capítulo; la observación pedagógica permanece pendiente.


**Comprobación para repetir sin ayuda:** Si en ambos casos el aislamiento sale True, puede que el supuesto intérprete base ya pertenezca a otro entorno; identifica la ruta antes de modificar el programa. Repite con 3 horas y demuestra 180 minutos sin atribuir el cálculo al aislamiento.
