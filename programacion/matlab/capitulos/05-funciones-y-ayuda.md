# 05 · Funciones y ayuda

[← Capítulo 04](04-decisiones-y-ciclos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Separar un cálculo reutilizable y consultar sus instrucciones.


### Antes de continuar

**Requisitos:** MATLAB ya disponible, una carpeta de práctica y el editor o ventana de comandos. Si no tienes acceso, realiza la predicción en papel y deja la ejecución pendiente; no contrates acceso.

**Recupera sin mirar:** Recuerda una regla que se repite y distinguir dato de resultado. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Nombre de archivo y función principal deben coincidir; la ayuda describe entradas/salida.

## Antes de escribir: la misma cuenta para varios pedidos

Una cooperativa vende bolsas de semillas. Cada bolsa cuesta una cantidad y cada pedido lleva varias bolsas. En lugar de repetir la multiplicación en cada pedido, vamos a dar un nombre a esa operación.

- Una **función** es un bloque con nombre que recibe datos (entradas) y puede entregar un resultado (salida). `function` inicia su definición. En `function total = costoPedido(cantidad, precio)`, `total` es la salida y `costoPedido` es el nombre elegido. Los paréntesis contienen entradas y las comas las separan. `=` en esa primera línea declara la salida; dentro del bloque asigna el resultado. `end` cierra la función.
- Al **llamar** `costoPedido(3, 8)` se asignan las entradas por orden: cantidad recibe 3, precio recibe 8. El asterisco `*` multiplica estos escalares. El resultado se obtiene asignando el valor a total dentro de la función, no mediante disp.
- `%` introduce un comentario que MATLAB no ejecuta. Las líneas de comentario inmediatamente después de la declaración sirven para explicar la función al usar `help costoPedido` en Command Window (ventana de comandos). El punto y coma evita mostrar resultados intermedios. `disp` muestra un valor.
- Guarda la primera función en un archivo con el mismo nombre, extensión `.m`, en la carpeta actual. No confundas el archivo de función con el guion de prueba.

### ¿Por qué?

Evitas que dos pedidos apliquen fórmulas diferentes por copiar una multiplicación de manera incorrecta.

### ¿Para qué?

Puedes cambiar los datos sin modificar la manera de calcularlos.

## Del ejemplo a una hipótesis

**Predice primero:** Tres bolsas valen ocho pesos cada una; predice qué devolverá la función. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Predice el resultado de tres bolsas a ocho. Abre el editor y guarda el siguiente archivo como `costoPedido.m`.

~~~matlab
function total = costoPedido(cantidad, precio)
% COSTOPEDIDO calcula el costo de una compra de bolsas.
% Entradas: cantidad de bolsas y precio por bolsa.
% Salida: costo total en pesos.
    total = cantidad * precio;
end
~~~

**2.** Desde la ventana de comandos, con esa carpeta como carpeta actual, escribe las siguientes llamadas, una por línea. No escribas el indicador de la consola.

~~~matlab
a = costoPedido(3, 8);
b = costoPedido(5, 8);
disp(a)
disp(b)
help costoPedido
~~~

Esperas 24, 40 y el texto descriptivo de ayuda. La segunda llamada no necesita cambiar el código. Prueba con cantidad 0: espera 0.

**3.** Si escribes mal el nombre de la función o el archivo está en otra carpeta, MATLAB puede indicar que no encuentra la función. Comprueba el nombre exacto y la carpeta actual. Si llamas con un solo dato y la función intenta usar el segundo, faltará una entrada. La fórmula presupone cantidades y precios no negativos; comprobar esas reglas requiere una decisión explícita.


![Dos entradas: tres bolsas y ocho pesos; función costoPedido multiplica; salida veinticuatro pesos.](../assets/mapa-05.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando varios cálculos siguen una regla común, separa la regla de los datos que cambian.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Crea `doble.m` con una función que devuelve dos veces una entrada; prueba 3 y 0.

**Aceptación:** Entrega archivo y función con nombre coherente; prueba entrada positiva y cero sin editar la fórmula.

#### 2 · Intermedia — transferencia

Diseña una función llamada `areaRectangulo` que reciba base y altura y devuelva el área. Escribe dos líneas de ayuda; comprueba 7 por 4, 2 por 9 y 0 por 5. Antes de ejecutar, predice cada resultado.

**Aceptación:** Prueba tres parejas base/altura y aporta ayuda que describa entradas y salida.

#### 3 · Difícil — creación y diagnóstico

Diseña una función para convertir unidades por cajas y piezas; documenta ayuda y verifica 2 por 7, 0 por 9 y 1 por 3.

**Incidencia sin causa revelada:** MATLAB dice función no reconocida. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Define los dos parámetros, comprueba tres casos y registra que ayuda y archivo corresponden a la misma función; diagnostica un nombre o carpeta incorrectos.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba retorno calculado para tres entradas, help y archivo. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Guarda triple.m con entrada y salida; prueba 4 y 0.
- En 7 días: Función areaRectangulo: prueba 6x2, 4x5 y 0x3; verifica ayuda de entradas.
- En 30 días: Una función unidades calcula cajas de 4, 2 y 0 por 7, 3 y 8; otro archivo mismo nombre está en otra carpeta: registra ruta y verifica la función correcta.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB pendiente. Las salidas son predicciones calculadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [function](https://www.mathworks.com/help/matlab/ref/function.html) · [help](https://www.mathworks.com/help/matlab/ref/help.html).

[← Capítulo 04](04-decisiones-y-ciclos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 06](06-conjuntos-y-logica.md) después de intentar las prácticas.
