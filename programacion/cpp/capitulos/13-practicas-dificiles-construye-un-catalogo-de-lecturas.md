# 13 · Prácticas difíciles: construye un catálogo de lecturas

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Prepara el terreno

**Antes de comenzar:** Capítulos 05–12; archivos ficticios y candidato independiente.

**Recupera sin mirar:** Explica diferencia entre ID duplicado y título duplicado. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** ID es clave, no título; validación de duplicados antecede modificación; carga, cambio, escritura y comprobación son etapas separadas; jamás uses archivo original como salida.

## Antes de seguir

El título describe el libro; el ID señala exactamente cuál registro cambiar. Valida primero lo que llegó, modifica el ID solicitado solo si existe y escribe el resultado en otra ruta. Diseña una prueba donde dos títulos coincidan y otra donde coincidan los IDs: solo una debe rechazarse al cargar.

## ¿Por qué?
El catálogo distingue libros por identificador. Un título repetido no es un error; repetir el identificador sí.

## ¿Para qué?
Carga registros con ID y título, modifica solo el ID indicado y escribe la copia candidata. Rechaza datos incompletos, IDs repetidos y ausentes antes de guardar.

## Evaluación acumulativa: ejercicios originales de repaso

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Recorrido: Leer registros, Cambiar por ID, Verificar la copia](../assets/13-recorrido.svg)

</details>

### Dos libros con el mismo título

Con 7 y 8 llamados Río, predice qué debe ocurrir al modificar 8 a Río revisado y al buscar 99.

<details>
<summary>Contrasta el ejemplo previo</summary>

Solo cambia 8. Buscar 99 devuelve ausente y no crea un registro nuevo.

</details>

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
El candidato se escribe en una carpeta de prueba, nunca en el original. El orden de salida es por ID, no por llegada. En un proyecto real, abre explícitamente tu archivo fuente y comprueba ese resultado antes de llamar a cargar.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Anterior](12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md) · [Volver a Programación](../../README.md)

## Evaluación acumulativa 3.0: tres casos nuevos

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Dos libros ID 11 y 12 llamados "Sol".

**Entregable, restricciones y aceptación:** cambia 12 a "Mar"; entrega ambos estados. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Prepara lote con mismo ID 11 para dos títulos y lote con distintos IDs pero títulos iguales.

**Entregable, restricciones y aceptación:** registra aceptación y candidatos. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Con dos libros válidos, pide modificar ID ausente y después uno existente en pruebas separadas.

**Entregable, restricciones y aceptación:** conserva fuente y comprueba candidato reabierto en la segunda. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Si un candidato tiene registro incorrecto, verifica carga, ID objetivo y salida; no reemplaces fuente. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: rehace el reto fácil con datos distintos, sin mirar.
- En 7 días: combina la práctica intermedia con el concepto recuperado al inicio.
- En 30 días: resuelve un caso análogo al difícil, con otro contexto, y conserva la comparación.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).
