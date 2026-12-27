# 12 · Separa un programa en módulos

[← Capítulo 11](11-guarda-datos-en-json.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Imagina que el programa de pedidos y el de inventario necesitan calcular etiquetas. Si ambos repiten la misma fórmula y mañana cambia, deberías corregir dos archivos. Puedes poner la fórmula en un archivo propio y utilizarla desde distintos programas. Hoy aprenderás a separar una función reutilizable de las instrucciones que muestran resultados, y a decidir cuándo se ejecutan estas últimas.

## Antes de avanzar

[Capítulo 06](06-divide-el-trabajo-en-funciones.md), [10](10-lee-una-tabla-csv.md) y [11](11-guarda-datos-en-json.md): ¿qué diferencia devolver un número y mostrarlo? ¿Qué indica `import`? ¿En qué carpeta guardas un programa de práctica?

Intenta responder sin mirar la solución. Si no puedes, vuelve a la referencia y practica otro ejemplo.

## Las piezas que vas a usar

- Un módulo es un archivo Python que reúne instrucciones y definiciones reutilizables. Ya empleaste los módulos `csv` y `json`. Ahora crearás uno propio, sin instalar nada.
- `def etiquetas(cajas):` recupera las funciones del capítulo 06. El nombre `etiquetas` identifica la función, `cajas` es el parámetro que recibe el dato, los paréntesis delimitan lo que recibe y los dos puntos abren el bloque. Con cuatro espacios de sangría, `return cajas * 3` calcula y devuelve el resultado; el asterisco significa multiplicar. No imprime el resultado.
- `import calculos` carga las definiciones del archivo `calculos.py` y deja el nombre del módulo disponible. Se escribe `calculos` sin comillas y sin el sufijo `.py` porque es el nombre del módulo, no una ruta de archivo. Python ejecuta las instrucciones de nivel superior de un módulo cuando lo carga por primera vez en ese proceso. Una definición `def` prepara una función, pero su cuerpo espera a que alguien la llame.
- `calculos.etiquetas(4)` llama la función del módulo. El punto conecta el nombre del módulo con el de su función y el 4 dentro de los paréntesis es el argumento que le enviamos. Como en capítulos anteriores, `print("Etiquetas:", calculos.etiquetas(4))` recibe dos argumentos separados por una coma; primero un texto entre comillas y luego el resultado de la función. Los paréntesis internos corresponden a la función y los externos al mensaje.
- Python crea un nombre especial `__name__` (dos guiones bajos a cada lado). Si ejecutas un archivo directamente, su valor es el texto `"__main__"`. Cuando lo importas desde otro archivo, en este caso su valor es `"calculos"`. No inventamos ni asignamos ese nombre; Python lo establece.
- `if __name__ == "__main__":` pregunta si el archivo está siendo ejecutado directamente. `==` compara, no asigna, las dos cadenas. Los dos puntos abren un bloque y sus cuatro espacios de sangría indican qué instrucciones dependen de la condición. La función está fuera de ese bloque para que pueda existir en ambos casos. El bloque permite mostrar una prueba solo cuando ejecutamos directamente el módulo.

- Usa siempre nombres de módulos propios que no coincidan con herramientas de Python (por ejemplo `csv.py`, `json.py`). No importes código desconocido: Python ejecuta instrucciones de nivel superior cuando lo carga. Para estas prácticas `from` no es necesario; mantenemos los nombres completos con `import` y punto. `>=` significa mayor o igual; `except ValueError` atiende la conversión fallida. `+=` actualiza un acumulador con la suma.

![Ejecutar calculos.py muestra su prueba; importarlo desde prepara_etiquetas.py deja disponible la función sin mostrar esa prueba.](../assets/mapa-12.svg)

También puedes importar una sola función: `from calculos import etiquetas`. A diferencia de `import calculos`, ahora puedes llamar `etiquetas(4)` sin escribir el nombre del módulo ni el punto. Es una forma alternativa; si dos módulos tienen funciones con el mismo nombre, la forma completa evita confundirlas. No ejecutes ambas variantes dentro del ejemplo principal. En otro archivo de práctica, una vez creado `calculos.py`, escribe solo:

~~~python
from calculos import etiquetas
print(etiquetas(2))
~~~

Predice el resultado y comprueba que el mensaje de prueba protegido por `if __name__ == "__main__":` no aparece al importar.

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

<details><summary>Contrasta después de registrar tu predicción</summary>

~~~text
Prueba: 6
~~~

</details>

Python ejecutó ese archivo como programa principal. Por eso entró al bloque de prueba una vez que definió la función.

**Paso 2.** En otro archivo, `prepara_etiquetas.py`, utiliza la misma función para cuatro cajas.

~~~python
import calculos

print("Etiquetas:", calculos.etiquetas(4))
~~~

Antes de ejecutar, anticipa si aparecerá la línea de prueba del primer archivo. Ejecuta `py prepara_etiquetas.py` o `python3 prepara_etiquetas.py` y compara.

<details><summary>Contrasta después de registrar tu predicción</summary>

~~~text
Etiquetas: 12
~~~

</details>

Al importar `calculos`, Python prepara la función pero no ejecuta el bloque de prueba porque `__name__` vale `"calculos"`. Luego el programa principal llama la función y muestra 12, sin imprimir `Prueba: 6`. Si ambas líneas aparecen, comprueba que la instrucción de prueba tenga cuatro espacios dentro del bloque `if`, no a su mismo nivel.

**Paso 3.** Cambia solo el número 4 por 0 en el segundo programa. Anota tu predicción antes de ejecutar. Después compara:

<details><summary>Comprueba el caso cero</summary>

`Etiquetas: 0`

</details>

Después imagina que se requieren cuatro etiquetas por caja y modifica la fórmula únicamente en `calculos.py`. Recupera cuatro cajas en el programa principal y vuelve a ejecutarlo; debería devolver 16. No hay que copiar la fórmula.

Si aparece `ModuleNotFoundError`, comprueba el nombre real del archivo y que los dos programas estén juntos. Si aparece `AttributeError`, revisa si el módulo define una función con exactamente el nombre usado. En este ejemplo trabajamos con enteros no negativos; la función no verifica entradas negativas ni texto (puedes aplicar la validación del capítulo 09).

### ¿Cuándo usarlo?

Cuando varias partes del programa comparten una regla o una tarea, o cuando separar responsabilidades facilita entender y comprobar el código. Un módulo sencillo no exige estructura complicada: empieza con archivos en la misma carpeta.

### Prácticas independientes

Realiza cada reto en una carpeta de práctica nueva. Antes de ejecutar, escribe tu predicción; guarda el código y una tabla con caso, predicción, salida observada y decisión. Las soluciones y pistas están aparte: no las abras hasta intentar resolver.

#### Fácil · Reutiliza una fórmula

Una clase necesita dos hojas por participante. Construye `materiales.py` con una función; una prueba de 3 participantes aparece únicamente al ejecutarlo directamente. `prepara_clase.py` importa la función para 5 participantes.

**Criterio de aceptación:** Entrega ambos archivos y salidas directa e importada, incluida la prueba con cero; no se debe imprimir la prueba directa al importar.

#### Intermedia · Mantén una regla compartida

Dos programas de salas calculan capacidad: cuatro personas por mesa. Escribe `capacidad.py` y dos consumidores independientes para 3 y 7 mesas; cambia el número por mesa a 5 solo en la función.

**Criterio de aceptación:** Entrega los tres archivos, salidas antes/después y confirma que el módulo no imprime nada al ser importado. La fórmula no aparece en los consumidores.

#### Difícil · Entrega un pequeño lector modular

Un cliente ficticio quiere sumar cantidades positivas de un CSV de dos campos. Crea `reglas_pedidos.py` con una función que recibe una cantidad de texto y devuelve un entero no negativo o cero para texto incorrecto/negativo. `informe_pedidos.py` leerá `pedidos.csv` con `Pan,3`, `Vaso,mal`, `Taza,-1`, `Lápiz`, `Agua,2`; omite filas sin dos campos. El módulo no imprime al importar.

**Criterio de aceptación:** Entrega los dos archivos, CSV y tabla de pruebas para 5 filas, archivo vacío y consulta de la función con cero. Declara que un valor inválido y cero no se distinguen bajo este contrato; no es apto para auditoría de errores.

[Pistas progresivas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

### Comprueba tu aprendizaje

¿Puedes explicar la regla, anticipar una salida, modificar un dato, corregir un error y justificar por qué el resultado cumple el encargo? Registra si lo resolviste sin ayuda, con una pista conceptual, varias pistas, solución o después de repetir. Si no coincide, observa el síntoma, formula dos causas posibles, revisa la línea o dato correspondiente, cambia una cosa y prueba de nuevo. Si necesitas copiar el procedimiento, vuelve a practicar con otros datos.

**Repaso posterior:**

- **24 h:** Crea modulo cajas.py con función unidades(cajas) que multiplica por 5 y otro archivo que la llama con 2.
- **7 días:** Dos consumidores necesitan etiquetas para 2 y 4 cajas, 3 por caja. Cambia la regla compartida a 4 y ejecuta ambos sin editarlos.
- **30 días:** Un módulo `precios.py` imprime «Prueba» al importarse y dos clientes repiten la antigua tarifa 7. Separa la función y la demostración protegida; prueba ambos clientes con 2 y 0 cajas al cambiar tarifa a 9.

**Validación 3.0 (27/12/2026):** 9 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente. Se conserva la comprobación histórica separada.

**Verificación:** 10 comprobaciones satisfactorias con Python 3.12.16 en Linux, ejecutando los fragmentos con nombres de módulo simulados y usando importaciones de módulos en memoria (ejemplo, cero, modificación, práctica). No se verificó el descubrimiento físico de archivos ni Windows/macOS.

Fuente: [Tutorial de Python: módulos y ejecución como programa](https://docs.python.org/3/tutorial/modules.html#executing-modules-as-scripts).

[← Capítulo 11](11-guarda-datos-en-json.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.


## Antes del siguiente módulo · evaluación acumulativa

Ya trabajaste lectura segura, campos, conversión, CSV/JSON y módulos sin efectos accidentales. Demuestra estas capacidades sin mirar la rectificación antes de continuar: [resuelve la evaluación de los capítulos 09–12](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-c). Usa la [rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Puedes utilizar apuntes de lecciones, pero anota toda ayuda; consultar la solución no cuenta como intento autónomo. Si no logras resolver, [refuerza el capítulo 10](10-lee-una-tabla-csv.md) y vuelve a intentar. No necesitas bloquear la navegación.

Cuando estés listo, [continúa con el capítulo 13](13-crea-un-entorno-de-practica-aislado.md).

**Comprobación del puente 3.1:** se ejecutó el nuevo ejemplo Python incluido en esta lección en Python 3.12.16/Linux, mediante [verificador de evaluaciones y puentes](../practicas/verificar_evaluaciones_3_1.py); las otras variantes nuevas de repaso no se certifican por este resultado.
