# 14 · Comprueba las reglas con pruebas

[← Capítulo 13](13-crea-un-entorno-de-practica-aislado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Si un programa calcula cuántas etiquetas hacen falta para preparar paquetes, un número correcto en pantalla no garantiza que todas las cantidades funcionen. Hoy vas a escribir una prueba automática que compara lo que esperas con lo que devuelve tu función. Verás también una prueba fallida a propósito para aprender a localizar el error. No instalaremos ninguna biblioteca adicional.

**Antes de empezar:** Capítulos 06, 12 y 13: define una función con return, descríbela sin ejecutarla, e identifica la carpeta donde se guardan el módulo y su prueba. ¿Qué diferencia hay entre imprimir y devolver un valor? ¿Por qué importar no debería ejecutar un programa completo?

## Las piezas que vas a usar

- Una prueba es una comprobación con datos y un resultado esperado. En una prueba unitaria se comprueba una parte pequeña del programa, por ejemplo una función, sin depender de la entrada por teclado.
- Recuperamos `def etiquetas(paquetes):` y `return paquetes * 4`. Los paréntesis reciben el dato, los dos puntos inician el bloque y los cuatro espacios de sangría indican el cuerpo de la función. `return` devuelve el resultado de multiplicar. El asterisco es la multiplicación.
- `import unittest` carga el módulo de pruebas incluido en Python. `import pedidos` importa nuestra función desde el archivo `pedidos.py`, como en el capítulo 12.
- Una clase es una definición que agrupa datos y funciones relacionadas. En esta práctica basta saber que `class PruebasPedidos(unittest.TestCase):` define un grupo de comprobaciones, utilizando como base `TestCase`, la clase del módulo `unittest` preparada para ejecutar pruebas. Los paréntesis indican de qué clase hereda; los dos puntos abren el bloque. No necesitas dominar herencia todavía.
- Dentro de la clase, `def test_cantidad(self):` define un método (una función de una clase). El prefijo `test_` permite que unittest reconozca ese método como prueba. `self` es el nombre habitual que recibe la instancia de la clase, de modo que el método puede usar sus herramientas de comprobación. unittest lo suministra al ejecutar la prueba; no escribimos el dato `self` manualmente.
- `self.assertEqual(pedidos.etiquetas(3), 12)` compara el resultado real (la llamada interna a `etiquetas` con 3) con el valor esperado 12. `assertEqual` termina la prueba como fallida si los valores no son iguales. La coma separa los dos argumentos, y el punto permite acceder a la función de un módulo o al método de comprobación.
- Observa la sangría: cuatro espacios dentro de la clase para definir cada método y ocho dentro de ese método para ejecutar la comparación.
- En la terminal, `python3 -B -m unittest -v prueba_pedidos` ejecuta las pruebas de un módulo. `-B` evita generar archivos de código compilado de Python mientras practicamos en una carpeta nueva (así no reutilizamos una copia recién escrita si cambiamos el código muy rápido). `-m` ejecuta un módulo, `-v` muestra el detalle de cada prueba, y `prueba_pedidos` es el nombre del archivo de pruebas sin `.py`. En Windows puedes usar `py` o la ruta del intérprete del entorno del capítulo 13. En Linux/macOS puedes sustituir `python3` por la ruta del entorno.

![La prueba calcula un valor real, lo compara con el esperado y distingue éxito de fallo.](../assets/mapa-14.svg)

### ¿Por qué?

Porque las pruebas nos permiten detectar cambios que rompen reglas que antes funcionaban. Un resultado correcto en una prueba apoya solo el caso examinado; no demuestra que todas las entradas posibles funcionen.

### ¿Para qué?

Separar la función del programa de pruebas, comprobar un caso normal y uno límite, y aprender a distinguir un fallo de una ejecución satisfactoria.

### ¿Cómo?

**Paso 1.** Crea una carpeta nueva de práctica y dos archivos juntos. En el editor guarda la regla en `pedidos.py`. La regla de este ejemplo solo admite cantidades enteras no negativas: no verifica otros valores.

~~~python
def etiquetas(paquetes):
    return paquetes * 4
~~~

**Paso 2.** Crea `prueba_pedidos.py`. Antes de escribir las comprobaciones, calcula con papel y lápiz cuántas etiquetas hacen falta para tres paquetes y para cero paquetes.

~~~python
import unittest
import pedidos

class PruebasPedidos(unittest.TestCase):
    def test_cantidad(self):
        self.assertEqual(pedidos.etiquetas(3), 12)

    def test_cero(self):
        self.assertEqual(pedidos.etiquetas(0), 0)
~~~

**Paso 3.** Desde la terminal de esa carpeta, ejecuta lo siguiente en Linux/macOS:

~~~bash
python3 -B -m unittest -v prueba_pedidos
~~~

En Windows con iniciador:

~~~powershell
py -B -m unittest -v prueba_pedidos
~~~

Si creaste un entorno para este proyecto, puedes utilizar `./.venv/bin/python -B -m unittest -v prueba_pedidos` o `.\.venv\Scripts\python.exe -B -m unittest -v prueba_pedidos` según tu sistema, siempre que el entorno exista. Verás el nombre de las dos pruebas junto a `ok` y al final una indicación similar a:

<details><summary>Contrasta después de registrar tu predicción</summary>

~~~text
Ran 2 tests in ...
OK
~~~

</details>

Los puntos representan un tiempo variable, no forman parte del resultado exacto. `OK` significa que todas las comprobaciones ejecutadas pasaron. Si obtienes `ModuleNotFoundError`, verifica que estés en la carpeta correcta y que los nombres coincidan. Si aparece `Ran 0 tests`, revisa que las funciones de prueba empiecen por `test_` y estén dentro de la clase.

**Paso 4.** Provoca un fallo deliberado: cambia únicamente la segunda parte de la comparación de tres paquetes, de 12 a 15, en `prueba_pedidos.py`. La regla sigue multiplicando por cuatro. Antes de ejecutar, predice qué caso seguirá pasando y cuál fallará.

El informe debe mostrar una prueba con `FAIL`, una comparación que incluye `12 != 15`, y al final una indicación de un fallo. Has pedido comparar 12, obtenido de la función, con 15, que es un valor esperado incorrecto. Corrige el valor de nuevo a 12 y comprueba que las dos pruebas regresan a `OK`. No modifiques la función para esconder una expectativa equivocada. Primero consulta la regla del problema.

### ¿Cuándo usarlo?

Cuando una regla de cálculo, validación o procesamiento de datos tiene resultados previsibles. Es útil repetir las pruebas después de cada modificación. Si más adelante necesitas rechazar números negativos, añade una regla de validación y una prueba explícita para ese caso.

### Prácticas independientes

Trabaja en carpetas de prueba y registra tu predicción antes de ejecutar. Los casos no requieren instalaciones nuevas ni datos reales.

**Fácil · Cuadernos.** Una caja contiene ocho cuadernos. Escribe una función que calcule la cantidad de cuadernos para un número entero no negativo de cajas y una prueba separada para 0 y 3 cajas. Predice antes de ejecutar. Entrega ambos archivos y el informe; se acepta si ejecutaste exactamente dos pruebas y comparaste resultados sin escribir el cálculo en la expectativa.

**Intermedia · Prueba de botellas.** Cada caja contiene seis botellas. Escribe una función que devuelva el número de botellas de una cantidad de cajas y un archivo separado de pruebas. Comprueba dos cajas, cuatro cajas y ninguna. Calcula los valores esperados antes de escribir el código. Cambia después la fórmula a cinco botellas por error, ejecuta las pruebas y explica qué casos detectan el problema y cuál no. Corrige la fórmula y repite hasta obtener tres pruebas que pasan.

Entrega ambos archivos, los resultados de tres pruebas y la evidencia del fallo deliberado y su corrección. Se acepta si el caso cero y los positivos se interpretan correctamente.

**Difícil · Diagnóstico independiente.** Una función de reparto debe devolver el costo de una cantidad de pases a 7 pesos cada uno. Recibes un informe de otro equipo: un caso de cero pases pasó, otro de tres pases falló, pero no consta si la regla o la expectativa era incorrecta. En una carpeta nueva construye tu propia función y tres pruebas (0, 3, 5), coteja en papel la regla y reproduce una discrepancia deliberada en un archivo auxiliar. Documenta qué comprobación distingue una regla errónea de una expectativa incorrecta, y deja el original intacto. Se acepta si el registro muestra un fallo detectado y la corrección comprobada.

**Autoevaluación:** indica si resolviste sin ayuda, con una pista, con varias, consultando solución o después de repetir. Explica qué regla te costó y a qué aprendizaje volverás.

**Repaso posterior:**

- **24 h:** Escribe la regla 9 etiquetas por caja y dos pruebas para 0 y 2.
- **7 días:** Crea una función que multiplica pases por 4 y tres pruebas 0,2,5. Cambia deliberadamente 4 por 3 en una copia y registra los fallos.
- **30 días:** Una prueba de 3 cajas de 6 esperaba 15; el programa devuelve 18. Revisa primero la expectativa manual, añade 0 y 5 y explica cómo distinguir error de la regla frente al de la prueba.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

<details><summary>Evidencias técnicas (abre después de resolver)</summary>

**Verificación de ejemplos y práctica original:** Python 3.12.16 en Linux: se ejecutaron los seis grupos desde archivos físicos, con `-B` en carpeta nueva. De 15 casos, 12 pasaron y 3 fallaron deliberadamente con los resultados previstos; se repitieron después de corregir. También se comprobó la lógica en memoria. Durante el ensayo rápido inicial, el código compilado almacenado podía ocultar un cambio inmediato; se repitió sin generarlo. Windows/macOS pendientes.

**Comprobación adicional 3.0:** ocho ejecuciones de grupos de pruebas con factores y expectativas diferenciadas. Los fallos deliberados (dos de fórmula, uno de expectativa) aparecen en los informes y las correcciones pasan. Validación pedagógica pendiente.

**Reproduce:** [Verificador de las prácticas 13–18](../../../herramientas/verificar_python_13_18.py).

</details>

Fuente: [unittest: documentación oficial de Python](https://docs.python.org/3/library/unittest.html).

[← Capítulo 13](13-crea-un-entorno-de-practica-aislado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 15](15-construye-un-verificador-de-archivos-sencillo.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-d).
