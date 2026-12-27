# 11 · Prácticas fáciles: explica y modifica un programa

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-lee-archivos-y-trata-errores.md) · [Siguiente →](12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md)

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Modelo → vector → consulta → salida](../assets/11-recorrido.svg)

</details>

## Prepara el terreno

**Antes de comenzar:** Capítulos 01–10, recuperación integral.

**Recupera sin mirar:** Explica diferencia entre contar registros y sumar cantidades. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** Repasa vectores, `struct`, if, comparación de umbral, RAII, funciones y lectura. No introduzcas nuevos conceptos.

## Antes de seguir

Recupera dos escenas anteriores: recorrer un vector y leer un archivo línea a línea. Primero prueba el caso mínimo de cada una sin cambiar la regla. Luego escribe una entrada de frontera, como una cantidad igual al umbral, y otra que no puedas leer. Explica qué diferencia quieres ver en la salida.

## ¿Por qué?
Leer y cambiar una parte pequeña del programa permite ver qué parte controla el resultado.

## ¿Para qué?
Repasar C++ desde la compilación hasta el manejo de archivos.

## Evaluación acumulativa: ejercicios originales de repaso

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### P1 · Control de existencias
Modela `Articulo` con `std::string nombre` e `int cantidad`. Recorre un `std::vector<Articulo>` para contar los artículos con cantidad mayor o igual a 5. Prueba 4, 5 y 8; prueba el vector vacío.

### P2 · Archivo de prueba
Lee `existencias.txt` con un `std::ifstream` local y suma sus enteros. Compara un archivo con 4 y 8, uno ausente y uno con la línea `mal` en lugar de un entero. Trabaja con archivos de prueba.

## ¿Cuándo usarlo?
Cuando puedes correr un ejemplo, pero todavía te cuesta modificarlo sin romperlo.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md) · [Índice](README.md)

[C++ Core Guidelines: recursos y duración](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii)

## Evaluación acumulativa 3.0: tres casos nuevos

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Un vector de fichas tiene cantidades 1,3,6.

**Entregable, restricciones y aceptación:** cuenta >=3 y prueba vacío. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Crea archivo de lectura con tres títulos y uno vacío.

**Entregable, restricciones y aceptación:** entrega resultados comparados con archivo ausente. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Una colección de títulos {"Sur","Norte","Este"} se busca y ordena sin alterar original. Entrega presencia de "Oeste", copia y original..

**Entregable, restricciones y aceptación:** . Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Si la agregación no coincide, inspecciona primero lectura, después filtro y suma. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: rehace el reto fácil con datos distintos, sin mirar.
- En 7 días: combina la práctica intermedia con el concepto recuperado al inicio.
- En 30 días: resuelve un caso análogo al difícil, con otro contexto, y conserva la comparación.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).
