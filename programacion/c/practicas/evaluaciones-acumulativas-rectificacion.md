# C · Rectifica las evaluaciones acumulativas

[Enunciados](../EVALUACIONES-ACUMULATIVAS.md)

No abras hasta registrar predicción y probar tu solución. Las propuestas describen una resolución posible; las nuevas evaluaciones todavía no tienen ejecución certificada.

## 01–05

- Define `int entradas(int paquetes, int capacidad) { return paquetes * capacidad; }` y guarda resultado en main.
- Compara `total >= 12`; recorre `for (int i = 1; i <= paquetes; ++i)` para imprimir filas.
- (2,5): total 10, no alcanza, dos filas. (3,4): 12, alcanza, tres filas. (0,8): 0, no alcanza, sin filas. El resumen se imprime fuera del bucle.
- Si 12 no alcanza, revisa inclusión del límite; si cero genera una fila, registra valor inicial y condición.

## 06–08

La suma inicial es 6. Con un arreglo `int estantes[] = {2, 4, 0};`, recorre con un índice menor que la cantidad de elementos. Una función `void ajustar(int *p, int cambio) { if (p != NULL) *p += cambio; }` recibe `&estantes[1]` y 3. Quedan {2, 7, 0}, suma 9. El ajuste no modifica el primero ni el tercero.

La etiqueta de siete bytes más salto y la de siete sin salto son válidas; ocho bytes y línea vacía se rechazan. Recupera el algoritmo de fgets del capítulo 07: reserva el terminador y comprueba el siguiente carácter si no hay salto en el búfer. Si tu resultado trunca una etiqueta, verifica qué sucede con el octavo byte antes de almacenar.

## 09–11

Define `typedef struct { char nombre[40]; int cantidad; } Registro;` y una función de total en el encabezado. En su implementación recorre los dos registros; main verifica la reserva con `malloc(2 * sizeof *registros)` antes de usar, inicializa ambos, llama a la función y libera. El total es 6. Separa escritura del total en archivo candidato: abre con wx, comprueba el resultado de escribir y cerrar, reabre con r y compara contenido con 6. Si candidato preexiste, la apertura falla y CONSERVAR sigue intacto. Si cambia la cantidad de registros, comprueba límite y tamaño antes de reservar.

Una solución que utiliza un arreglo fijo es útil para comprobar el cálculo, pero no completa el requisito de memoria dinámica. Una ejecución correcta no demuestra por sí sola que la escritura resista un apagón. Registra la primera etapa que no coincidió y comprueba tras corregir.
