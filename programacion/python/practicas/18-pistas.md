# 18 · Pistas

[← Volver a la práctica](../capitulos/18-practicas-avanzadas.md)

1. Lee el primer registro para comparar el encabezado completo. No confundas un CSV vacío con uno que tiene encabezado sin datos.
2. Usa una lista de códigos aceptados y otra de errores. Antes de leer posiciones, compara la longitud de la fila con dos.
3. Limpia el código, convierte el segundo campo a una cantidad entera en otra variable, y comprueba que sea positiva. Si una fila falla, añade posición y motivo a la lista de errores; continúa el ciclo.
4. Comprueba duplicados solo al final de las demás reglas. Agrega el código a la lista únicamente al aceptar la fila.
5. Devuelve el informe al terminar; en el bloque principal, captura las excepciones de lectura antes de imprimir el resultado. Comprueba estados 0, 1 y 2.
6. Para una prueba de unidad, crea un archivo en memoria con dos filas. Comprueba el diccionario devuelto. Para comprobar la ejecución completa, crea archivos físicos en una carpeta de práctica y observa el estado y la salida.

[Rectifica tu solución](18-rectifica-tu-solucion.md)
