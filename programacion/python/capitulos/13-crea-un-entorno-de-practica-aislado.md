# 13 · Crea un entorno de práctica aislado

[← Capítulo 12](12-separa-un-programa-en-modulos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 14 · Comprueba las reglas con pruebas.

Imagina que tienes dos proyectos de Python: uno funciona con una biblioteca antigua y el otro necesita una versión nueva. Si ambos usan las mismas bibliotecas instaladas para toda la computadora, un cambio puede romper el proyecto anterior. Hoy prepararás un espacio independiente para ejecutar programas de práctica sin cambiar la instalación habitual de Python.

## Las piezas que vas a usar

- El intérprete es el programa que lee y ejecuta tus instrucciones Python. Hasta ahora has llamado al que ya tienes instalado.
- Una biblioteca reúne código que puedes reutilizar. Algunas vienen con Python, como `json`; otras se instalan por separado. No vamos a descargar ninguna.
- Un entorno virtual es una carpeta que permite usar el intérprete y un conjunto separado de bibliotecas. No es una máquina virtual, ni impide que tu código pueda leer archivos de tu usuario. Sigue siendo importante practicar con archivos ficticios.
- `py -m venv --without-pip .venv` usa el iniciador de Python de Windows (si está disponible). En Linux/macOS usamos `python3`. La opción `-m` pide ejecutar un módulo como programa; `venv` es el módulo de Python que crea entornos; `--without-pip` omite la instalación inicial de pip, herramienta para gestionar paquetes. Es una opción útil para esta práctica, que usa solo bibliotecas incluidas. El último argumento, `.venv`, es el nombre de una carpeta nueva. El punto inicial forma parte del nombre y en algunos sistemas la carpeta puede quedar oculta.
- No es necesario activar nada ni modificar políticas de ejecución. En PowerShell, `.` seguido por una barra invertida significa que la ruta parte de la carpeta actual. `Scripts` contiene el intérprete del entorno en Windows. En Linux/macOS, `./` indica la carpeta actual, las barras normales separan carpetas y `bin` contiene el intérprete. Usaremos la ruta completa relativa en lugar de asumir que `python` o `py` elige el entorno correcto.
- `import sys` carga un módulo de la biblioteca estándar con datos del intérprete. `sys.prefix` identifica su entorno actual y `sys.base_prefix` la instalación base. El punto accede a un atributo del módulo. `!=` compara si dos valores son distintos: devuelve `True` (verdadero) o `False` (falso). En `print("Entorno aislado:", sys.prefix != sys.base_prefix)`, las comillas delimitan el texto, los paréntesis contienen los argumentos, la coma separa el texto del resultado de la comparación y el signo de dos puntos dentro del texto solo se imprime.

![El Python base crea una carpeta de entorno; el programa utiliza su intérprete sin modificar el de origen.](../assets/mapa-13.svg)

### ¿Por qué?

Para reducir interferencias entre las dependencias de proyectos distintos y saber con qué intérprete se ejecuta cada archivo.

### ¿Para qué?

Crear una carpeta nueva de trabajo, distinguir el Python base del entorno y ejecutar un mismo programa de dos maneras para comprobarlo.

### ¿Cómo?

**Paso 1.** Crea una carpeta vacía llamada `practica-entorno` desde el explorador de archivos. Abre la terminal en esa carpeta como aprendiste en el capítulo 01. No uses una carpeta de un proyecto existente ni reutilices una carpeta `.venv` ajena.

Ejecuta solo el comando de tu sistema en la terminal (no dentro de un archivo Python).

Windows con iniciador Python:
~~~powershell
py -m venv --without-pip .venv
~~~

Linux/macOS:
~~~bash
python3 -m venv --without-pip .venv
~~~

Si no hay mensajes y reaparece el indicador de la terminal, comprueba que se creó `.venv` y que contiene `pyvenv.cfg`. Crear el entorno no suele imprimir un mensaje de éxito. Si el módulo no está disponible, consulta al responsable del equipo o la documentación de tu instalación; no necesitas cambiar configuraciones de seguridad.

**Paso 2.** En el editor crea el archivo `comprueba_entorno.py` fuera de `.venv`, en la misma carpeta en la que la creaste. Escribe:

~~~python
import sys

print("Entorno aislado:", sys.prefix != sys.base_prefix)
~~~

**Paso 3.** Predice qué resultado mostraría si utilizaras Python base, fuera de otro entorno virtual. Ejecuta `py comprueba_entorno.py` en Windows con iniciador o `python3 comprueba_entorno.py` en Linux/macOS, desde una terminal que no tenga ningún entorno activo. El resultado esperado es:

~~~text
Entorno aislado: False
~~~

Si aparece `True`, ya estabas usando otro entorno; no lo desactives ni alteres si pertenece a otro proyecto. Abre una terminal en condiciones normales para comparar. 

**Paso 4.** Ejecuta el mismo archivo usando el intérprete de la carpeta nueva. Windows (PowerShell):

~~~powershell
.\.venv\Scripts\python.exe comprueba_entorno.py
~~~

Linux/macOS:

~~~bash
./.venv/bin/python comprueba_entorno.py
~~~

Salida esperada:

~~~text
Entorno aislado: True
~~~

Un mismo archivo produjo dos respuestas porque fue ejecutado con intérpretes de entornos distintos. Si aparece un error de ruta, revisa la carpeta actual y si la creación del entorno terminó correctamente. No guardes tus programas ni subas `.venv` a Git: conserva el código por separado, pues el entorno se puede volver a crear.

### ¿Cuándo usarlo?

Al iniciar un proyecto que tendrá dependencias propias o cuando quieras reproducir una práctica sin mezclar bibliotecas. Para scripts pequeños que solo usan bibliotecas estándar aún puede ser útil, aunque no siempre es necesario.

### Práctica

Una compañera quiere practicar con un programa de conversión de horas a minutos sin interferir con otro proyecto. Crea una segunda carpeta vacía y un entorno independiente llamado `.venv`. Escribe un archivo que indique si está en un entorno virtual y muestre los minutos de dos horas usando una multiplicación por 60. Predice la salida antes de ejecutar con el intérprete de ese entorno. Después compara con el intérprete base. Explica qué parte cambia y por qué, sin modificar la instalación del sistema.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Verificación:** Python 3.12.16 en Linux: se crearon dos entornos físicos desechables sin pip; el ejemplo y la práctica mostraron `False` con el intérprete base y `True` con el del entorno (cuatro ejecuciones). Se comprobó el archivo `pyvenv.cfg` y que la práctica mantiene 120 minutos. Windows y macOS siguen pendientes. Sintaxis contrastada con documentación oficial.

Fuente: [Documentación oficial del módulo venv](https://docs.python.org/3/library/venv.html) · [Entornos virtuales de Python](https://docs.python.org/3/tutorial/venv.html).

[← Capítulo 12](12-separa-un-programa-en-modulos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 14 · Comprueba las reglas con pruebas.
