# 18 · Pistas

[← Volver a la práctica](../capitulos/18-practicas-avanzadas.md)

Abre una pista por vez y vuelve a intentar la actividad antes de abrir la siguiente. Registra el nivel de ayuda.

## Fácil · Contrato

<details><summary>Pista 1 · Recuerda</summary>

Recuerda que una fila tiene campos y un encabezado establece sus nombres.

</details>

<details><summary>Pista 2 · Pregunta</summary>

El registro E05 solo tiene un campo; puede consultarse cantidad sin comprobar longitud?

</details>

<details><summary>Pista 3 · Organiza</summary>

Para A01 repetido y C03,cero, dibuja columnas forma, código, cantidad y duplicado; no marques dos motivos de la misma fila.

</details>

<details><summary>Pista 4 · Estructura</summary>

Recorre los registros sin sumar los rechazados; anota posición y motivo.

</details>


## Intermedia · Implementación

<details><summary>Pista 1 · Recuerda</summary>

revisar recibe archivo, valida encabezado y retorna el informe, mientras principal distingue lectura fallida.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Si A01 aparece primero con cantidad inválida y luego con número positivo, cuándo se agrega a los códigos aceptados?

</details>

<details><summary>Pista 3 · Organiza</summary>

Ordena lectura, verificación de encabezado, recorrido, informe y estado.

</details>

<details><summary>Pista 4 · Estructura</summary>

Usa `csv.reader`, una lista de códigos aceptados, otra de errores y devuelve el informe cuando termine el recorrido; usa pruebas de unidad para separar la regla de la lectura física.

</details>


## Difícil · Reproducibilidad

<details><summary>Pista 1 · Recuerda</summary>

Un programa reproducible mantiene reglas y entrada constantes.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué evidencia distingue una repetición del mismo resultado de un cambio en el archivo?

</details>

<details><summary>Pista 3 · Organiza</summary>

Conserva una copia y registra salida y estado de cada ejecución.

</details>

<details><summary>Pista 4 · Estructura</summary>

Repite con el mismo CSV, compara ambos JSON, estados y contenidos; luego añade un caso que demuestre que un código inicialmente rechazado aún puede aceptarse.

</details>



[Rectifica tu solución](18-rectifica-tu-solucion.md)
