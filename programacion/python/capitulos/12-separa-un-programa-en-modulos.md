# 12 · Separa un programa en módulos

[← Capítulo 11](11-guarda-datos-en-json.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Crea un entorno de práctica aislado.

Imagina que el programa de pedidos y el de inventario necesitan calcular etiquetas. Si ambos repiten la misma fórmula y mañana cambia, deberías corregir dos archivos. Puedes poner la fórmula en un archivo propio y utilizarla desde distintos programas. Hoy aprenderás a separar una función reutilizable de las instrucciones que muestran resultados, y a decidir cuándo se ejecutan estas últimas.

## Las piezas que vas a usar

- Un módulo es un archivo Python que reúne instrucciones y definiciones reutilizables. Ya empleaste los módulos `csv` y `json`. Ahora crearás uno propio, sin instalar nada.
- `def etiquetas(cajas):` recupera las funciones del capítulo 06. El nombre `etiquetas` identifica la función, `cajas` es el parámetro que recibe el dato, los paréntesis delimitan lo que recibe y los dos puntos abren el bloque. Con cuatro espacios de sangría, `return cajas * 3` calcula y devuelve el resultado; el asterisco significa multiplicar. No imprime el resultado.
- `import calculos` carga las definiciones del archivo `calculos.py` y deja el nombre del módulo disponible. Se escribe `calculos` sin comillas y sin el sufijo `.py` porque es el nombre del módulo, no una ruta de archivo. Python ejecuta las instrucciones de nivel superior de un módulo cuando lo carga por primera vez en ese proceso. Una definición `def` prepara una función, pero su cuerpo espera a que alguien la llame.
- `calculos.etiquetas(4)` llama la función del módulo. El punto conecta el nombre del módulo con el de su función y el 4 dentro de los paréntesis es el argumento que le enviamos. Como en capítulos anteriores, `print("Etiquetas:", calculos.etiquetas(4))` recibe dos argumentos separados por una coma; primero un texto entre comillas y luego el resultado de la función. Los paréntesis internos corresponden a la función y los externos al mensaje.
- Python crea un nombre especial `__name__` (dos guiones bajos a cada lado). Si ejecutas un archivo directamente, su valor es el texto `"__main__"`. Cuando lo importas desde otro archivo, en este caso su valor es `"calculos"`. No inventamos ni asignamos ese nombre; Python lo establece.
- `if __name__ == "__main__":` pregunta si el archivo está siendo ejecutado directamente. `==` compara, no asigna, las dos cadenas. Los dos puntos abren un bloque y sus cuatro espacios de sangría indican qué instrucciones dependen de la condición. La función está fuera de ese bloque para que pueda existir en ambos casos. El bloque permite mostrar una prueba solo cuando ejecutamos directamente el módulo.

![Ejecutar calculos.py muestra su prueba; importarlo desde prepara_etiquetas.py deja disponible la función sin mostrar esa prueba.](../assets/mapa-12.svg)

### ¿Por qué?

Separar el cálculo de la presentación hace posible reutilizar la regla sin copiarla. Al corregirla en un lugar, los programas que la utilizan obtendrán el resultado actualizado en su próxima ejecución.

### ¿Para qué?

Construir programas pequeños que se puedan mantener. Un módulo puede contener funciones y datos; en este ejercicio solo guarda una función y una comprobación manual. No creamos paquetes ni instalamos bibliotecas.

### ¿Cómo?

Crea una carpeta nueva y guarda estos dos archivos en ella con el editor. Asegúrate de que ambos terminen en `.py` y no en `.py.txt`. No uses nombres como `json.py` o `csv.py`, que podrían ocultar módulos de la biblioteca estándar.

**Paso 1.** Escribe la función en `calculos.py`. Cada caja requiere tres etiquetas. Antes de ejecutar, predice qué valor devuelve para dos cajas.

~~~python
def etiquetas(cajas):
    return cajas * 3

if __name__ == "__main__":
    print("Prueba:", etiquetas(2))
~~~

Ejecuta `py calculos.py` desde la terminal de esa carpeta en Windows con iniciador Python, o `python3 calculos.py` en Linux/macOS.

~~~text
Prueba: 6
~~~

Python ejecutó ese archivo como programa principal. Por eso entró al bloque de prueba una vez que definió la función.

**Paso 2.** En otro archivo, `prepara_etiquetas.py`, utiliza la misma función para cuatro cajas.

~~~python
import calculos

print("Etiquetas:", calculos.etiquetas(4))
~~~

Ejecuta `py prepara_etiquetas.py` o `python3 prepara_etiquetas.py`. Anticipa si aparecerá la línea de prueba del primer archivo.

~~~text
Etiquetas: 12
~~~

Al importar `calculos`, Python prepara la función pero no ejecuta el bloque de prueba porque `__name__` vale `"calculos"`. Luego el programa principal llama la función y muestra 12, sin imprimir `Prueba: 6`. Si ambas líneas aparecen, comprueba que la instrucción de prueba tenga cuatro espacios dentro del bloque `if`, no a su mismo nivel.

**Paso 3.** Cambia solo el número 4 por 0 en el segundo programa. Predice la salida: `Etiquetas: 0`. Después imagina que se requieren cuatro etiquetas por caja y modifica la fórmula únicamente en `calculos.py`. Recupera cuatro cajas en el programa principal y vuelve a ejecutarlo; debería devolver 16. No hay que copiar la fórmula.

Si aparece `ModuleNotFoundError`, comprueba el nombre real del archivo y que los dos programas estén juntos. Si aparece `AttributeError`, revisa si el módulo define una función con exactamente el nombre usado. En este ejemplo trabajamos con enteros no negativos; la función no verifica entradas negativas ni texto (puedes aplicar la validación del capítulo 09).

### ¿Cuándo usarlo?

Cuando varias partes del programa comparten una regla o una tarea, o cuando separar responsabilidades facilita entender y comprobar el código. Un módulo sencillo no exige estructura complicada: empieza con archivos en la misma carpeta.

### Práctica

Para una actividad escolar, cada participante necesita dos hojas. Escribe el módulo `materiales.py` con una función que calcule las hojas según participantes, y una prueba que muestre el resultado de tres participantes solo al ejecutar directamente el módulo. Escribe otro programa `prepara_clase.py` que importe el módulo, solicite el cálculo para cinco participantes y muestre el total. Anota las dos salidas esperadas antes de ejecutar. Verifica también cero participantes y demuestra que importar el módulo no muestra la prueba.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Verificación:** 10 comprobaciones satisfactorias con Python 3.12.16 en Linux, ejecutando los fragmentos con nombres de módulo simulados y usando importaciones de módulos en memoria (ejemplo, cero, modificación, práctica). No se verificó el descubrimiento físico de archivos ni Windows/macOS.

Fuente: [Tutorial de Python: módulos y ejecución como programa](https://docs.python.org/3/tutorial/modules.html#executing-modules-as-scripts).

[← Capítulo 11](11-guarda-datos-en-json.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Crea un entorno de práctica aislado.
