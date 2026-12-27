# 01 · Entorno y primer cálculo

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Obtener 24 y ejecutar un archivo .m.


### Antes de continuar

**Requisitos:** Una sesión MATLAB disponible o una hoja para predecir sin ejecutar. No requiere conceptos anteriores ni comprar una licencia.

**Dos formas de avanzar:** Si no tienes acceso a MATLAB, resuelve en papel las matrices, índices y cálculos. La ejecución, mensajes de error y gráficas reales permanecen pendientes. No compres una licencia para seguir la ruta; la guía explica el entorno y el archivo .m.

**Explora antes de empezar:** Imagina una compra de 4 cajas con 6 lápices cada una. Cómo repetirías esa cuenta si cambia el número de cajas? No necesitas haber utilizado MATLAB.

**La regla que vamos a investigar:** `=` asigna; `*` multiplica escalares y `disp` muestra.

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

## Del ejemplo a una hipótesis

**Predice primero:** Predice el total de cuatro grupos de seis. Qué parte de la instrucción realiza la cuenta? Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Cuenta a mano: 24; Editor: lapices.m; Ejecutar y comprobar: 24.](../assets/mapa-01.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Usa la ventana de comandos para experimentar con una cuenta breve; utiliza el script para conservar los pasos y repetirlos.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Guarda en un `.m` el cálculo de 4 bandejas de 6 unidades, muestra resultado y repite con cero.

**Aceptación:** Entrega el archivo .m con los datos y cálculo; prueba cantidad positiva y cero, no una salida codificada a mano.

#### 2 · Intermedia — transferencia

Tienes tres cajas de nueve marcadores. Predice el total, crea `marcadores.m` y muestra el resultado. Cambia luego a cero cajas y explica por qué no aparece un error.

**Aceptación:** Coteja tu predicción de los marcadores y repite con cero cajas; distingue valor normal de error.

#### 3 · Difícil — creación y diagnóstico

Un taller tiene 2 paquetes de 8 y 3 de 5. Calcula y muestra total; cambia solo el primer número de paquetes a 0.

**Incidencia sin causa revelada:** El editor contiene el archivo pero la ventana muestra resultado viejo. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Mantén dos productos y suma reproducibles; cambia solo un dato y documenta la comprobación de que se ejecutó el archivo correcto.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba ejecuta o predice 24 y 0; identifica archivo. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Calcula en un .m cinco bandejas de cuatro unidades y cambia bandejas a cero.
- En 7 días: Calcula 2 cajas de 6 y 3 de 4 en un solo archivo, muestra cada subtotal y el total.
- En 30 días: Tu taller cambia 6 cajas de 4 a 0 cajas, pero el archivo muestra 24: registra qué archivo corriste, cambia cantidad y comprueba ambos casos.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Comprobación editorial:** se cotejó la sintaxis con las fuentes oficiales. No hay MATLAB disponible en el entorno de revisión: ejecución pendiente. Las salidas son resultados esperados, no un registro de pruebas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Inicio en MATLAB](https://www.mathworks.com/help/matlab/getting-started-with-matlab.html) · [Scripts](https://www.mathworks.com/help/matlab/matlab_prog/create-scripts.html) · [disp](https://www.mathworks.com/help/matlab/ref/disp.html).

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 02](02-variables-matrices-e-indices.md) después de intentar las prácticas.
