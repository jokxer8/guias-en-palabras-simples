# 01 · Entorno y primer cálculo

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** Variables, matrices e índices

**Meta:** Obtener 24 y ejecutar un archivo .m.

## Antes de escribir: una calculadora que puede guardar instrucciones

Cuatro paquetes contienen seis lápices cada uno. Puedes contar 24 a mano, pero si mañana cambia la cantidad, conviene guardar la cuenta para repetirla. MATLAB es un entorno de cálculo y un lenguaje especialmente útil para trabajar con números organizados. No es una hoja de cálculo: escribes instrucciones que pueden volver a ejecutarse.

Las piezas:

- La **ventana de comandos** recibe instrucciones inmediatas. El indicador `>>` marca dónde escribir; no lo copies. Presiona Enter para pedirle que calcule.
- El **editor** guarda varias instrucciones en un archivo de texto llamado *script*. La extensión `.m` indica que contiene código MATLAB.
- `*` multiplica dos números; no uses la letra x. `=` asigna el valor de la derecha a un nombre, o **variable**, como `total`.
- El punto y coma `;` al final oculta la salida automática de esa instrucción, pero no impide calcular ni guardar su valor.
- `disp()` es una función ya preparada para mostrar un valor. Los paréntesis delimitan qué valor le entregamos; sin comillas, un nombre se interpreta como variable.

### ¿Por qué?

La cuenta a mano es una referencia independiente. Si el programa devuelve otro valor, sabes que hay un problema aunque MATLAB no muestre ningún error.

### ¿Para qué?

Para distinguir una instrucción inmediata de un archivo que puedes guardar, abrir y ejecutar otra vez.

![Cuenta a mano: 24; Editor: lapices.m; Ejecutar y comprobar: 24.](../assets/mapa-01.svg)

### ¿Cómo?

**1. Elige un entorno.** Si ya tienes MATLAB de escritorio, ábrelo. Si dispones de cuenta institucional, verifica tu acceso en el [portal PUCMM de MathWorks](https://es.mathworks.com/academia/tah-portal/pontificia-universidad-catolica-madre-y-maestra-40638449.html). No se confirma aquí tu licencia personal. [MATLAB Online Basic](https://www.mathworks.com/products/matlab-online/matlab-online-versions.html) ofrece hasta 20 horas al mes sin costo bajo sus condiciones; consulta disponibilidad. No es necesario contratar nada. Usa solo datos ficticios.

**2. Haz la cuenta en la ventana de comandos.** Escribe `4 * 6` y presiona Enter. Sin variable explícita, MATLAB suele mostrar el resultado en `ans`, nombre temporal para la última respuesta. Esperas 24.

**3. Guarda la operación.** Crea una carpeta de práctica nueva. En MATLAB, selecciónala como carpeta actual (Current Folder o Files, según versión). Abre New Script (nuevo script), escribe la asignación y luego la instrucción que muestra el total.

~~~matlab
total = 4 * 6;
disp(total)
~~~

Guarda como `lapices.m`. Presiona Run (ejecutar) en el editor. Si te pide cambiar a la carpeta del script, comprueba que es la carpeta de práctica antes de aceptar. Esperas:

~~~text
24
~~~

Los nombres de botones pueden variar entre versiones. El número aparece porque `disp` lee la variable, no por el punto y coma.

**4. Reconoce un error.** Quita temporalmente el paréntesis de cierre de `disp(total)`. Guarda y ejecuta; MATLAB debe señalar un problema de sintaxis. Revisa el archivo y línea que indica el mensaje. Repón el paréntesis, guarda y compara con el resultado anterior. Si la salida está vacía, revisa que hayas incluido `disp(total)`. No cambies configuraciones ni reinstales por este error.

### ¿Cuándo usarlo?

Usa la ventana de comandos para experimentar con una cuenta breve; utiliza el script para conservar los pasos y repetirlos.

### Práctica

Tienes tres cajas de nueve marcadores. Predice el total, crea `marcadores.m` y muestra el resultado. Cambia luego a cero cajas y explica por qué no aparece un error.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Comprobación editorial:** se cotejó la sintaxis con las fuentes oficiales. No hay MATLAB disponible en el entorno de revisión: ejecución pendiente. Las salidas son resultados esperados, no un registro de pruebas.

Fuentes: [Inicio en MATLAB](https://www.mathworks.com/help/matlab/getting-started-with-matlab.html) · [Scripts](https://www.mathworks.com/help/matlab/matlab_prog/create-scripts.html) · [disp](https://www.mathworks.com/help/matlab/ref/disp.html).

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** Variables, matrices e índices
