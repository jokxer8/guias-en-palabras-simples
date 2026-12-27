# 12 · Prácticas intermedias: resuelve búsquedas y cambios de datos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-practicas-faciles-explica-y-modifica-un-programa.md)

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Encuentra por ID → valida → modifica → ordena una copia](../assets/12-recorrido.svg)

</details>

## Prepara el terreno

**Antes de comenzar:** Capítulos 05–07, vector, búsquedas y estructuras.

**Recupera sin mirar:** Distingue ID, índice y cantidad. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** ID identifica registro y no posición; las comparaciones del orden deben resolver empates; conserva original y ordena una copia; si usas un comparador específico, estudia primero el puente siguiente.

## Puente: dos criterios para ordenar

Si dos registros tienen cantidades 4 y 2, el primero precede al segundo. Si ambos tienen 4, mira los IDs: el ID 3 debe aparecer antes del 5. La función comparadora puede recibir dos fichas por referencia constante y devolver `true` si la primera debe aparecer antes que la segunda. Primero compara cantidades distintas; solo en igualdad compara ID ascendente. Para trabajar con `sort`, puedes usar una función con nombre que devuelva bool, definida antes de main. El tercer argumento de sort es esa regla. No devuelve un número; devuelve una decisión estricta (si las dos claves son iguales, false). Comprueba casos (ID5,4) frente a (ID3,4) y (ID7,2).

## Antes de seguir

Un ID es la identidad del registro, no la posición que ocupa. Dibuja el vector antes de buscar y otra vez después del cambio; después dibuja por separado la vista que ordenarás. Con una búsqueda sin coincidencia, predice cuáles de esos dibujos deben quedarse iguales.

## ¿Por qué?
Buscar y cambiar son pasos distintos: una búsqueda fallida no debería mover tus datos.

## ¿Para qué?
Actualizar una colección y preparar una vista sin alterar el orden original.

## Evaluación acumulativa: ejercicios originales de repaso

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### P3 · Actualiza por ID
En un vector de pares ID/cantidad [(30, 4), (10, 8), (20, 1)], cambia la cantidad de ID 10 a 5. Rechaza actualizar ID 99 y rechaza cantidades negativas sin tocar el vector.

### P4 · Genera un resumen reproducible
Ordena una copia de la colección anterior por cantidad descendente y por ID ascendente en empates. Prueba un empate cambiando también ID 20 a 5 y comprueba que el vector original no cambió de orden.

## ¿Cuándo usarlo?
Cuando los registros necesitan una identidad estable, incluso después de ordenarlos.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md) · [Índice](README.md)

[C++ Core Guidelines: recursos y duración](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii)



## Evaluación acumulativa 3.0: tres casos nuevos

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Con IDs 3 y 7, cantidades 2 y 4, cambia 7 a 6.

**Entregable, restricciones y aceptación:** prueba ID 9. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Actualiza ID 7 a -1 y después a 0.

**Entregable, restricciones y aceptación:** entrega estados y conservación de datos. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Con los IDs 5,7,3 y cantidades 4,2,4, construye vista descendente por cantidad, desempata ascendente ID.

**Entregable, restricciones y aceptación:** verifica original. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una actualización afecta otra fila: revisa ID solicitado y datos antes/después. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Con IDs 1 y 5, cantidades 1 y 2, cambia ID5 a 9 y prueba 8 ausente.
- En 7 días: Intenta actualizar ID5 a -2 y luego a 0; registra ambos bool y cantidades.
- En 30 días: Con IDs 9,2,5 y cantidades 3,3,5, ordena copia por cantidad descendente e ID ascendente, no cambies original.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 13](13-practicas-dificiles-construye-un-catalogo-de-lecturas.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
